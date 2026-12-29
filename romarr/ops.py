"""Operating ROMarr: metrics, rate limiting, backup and export.

Four things every mature *arr has and none of which is clever. What they have
in common is that each one is trivial to get subtly wrong in a way nobody
notices until the day it matters:

  * a metrics endpoint that is open when the rest of the app is not,
  * a rate limiter that counts the wrong thing and locks out the operator,
  * a backup that quietly contains every password in plain text,
  * an export that corrupts a title containing a comma.
"""

from __future__ import annotations

import csv
import base64
import io
import json
import logging
import secrets
import struct
import threading
import time
from collections import deque
from dataclasses import dataclass, field

from Cryptodome.Cipher import AES
from Cryptodome.Hash import SHA256
from Cryptodome.Protocol.KDF import PBKDF2

log = logging.getLogger(__name__)


# --- Prometheus -------------------------------------------------------------

def _escape(value: str) -> str:
    return str(value).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def render_metrics(stats: dict) -> str:
    """Prometheus text exposition, built from a plain dict.

    Deliberately not a client library. The format is six lines of rules, and
    the dependency would be larger than the feature -- ROMarr is stdlib plus
    `requests` and that is worth keeping.
    """
    lines: list[str] = []

    def emit(name: str, kind: str, help_text: str, value, labels=None):
        full = f"romarr_{name}"
        if not any(line.startswith(f"# TYPE {full} ") for line in lines):
            lines.append(f"# HELP {full} {help_text}")
            lines.append(f"# TYPE {full} {kind}")
        if labels:
            rendered = ",".join(f'{k}="{_escape(v)}"' for k, v in labels.items())
            lines.append(f"{full}{{{rendered}}} {value}")
        else:
            lines.append(f"{full} {value}")

    emit("up", "gauge", "Always 1; scrape failure is the signal for down.", 1)
    emit("platforms", "gauge", "Platforms ROMarr can request.",
         int(stats.get("platforms") or 0))
    emit("queue_size", "gauge", "Items currently queued.",
         int(stats.get("queued") or 0))
    emit("library_items", "gauge", "ROMs known in the library.",
         int(stats.get("library_items") or 0))
    emit("wanted_items", "gauge", "Games wanted but not yet found.",
         int(stats.get("wanted") or 0))
    emit("blocklist_size", "gauge", "Releases that will never be taken.",
         int(stats.get("blocklist") or 0))
    emit("uptime_seconds", "counter", "Seconds since start.",
         int(stats.get("uptime_seconds") or 0))

    for name, ok in (stats.get("dependencies") or {}).items():
        emit("dependency_up", "gauge",
             "1 when a configured dependency answered.",
             1 if ok else 0, {"name": name})

    # Import outcomes by DAT verdict. This is the series no other tool in this
    # category can publish, and the one worth alerting on: a rising
    # `verified="bad-dump"` means an indexer has started serving corrupt
    # dumps, which nothing else would surface until somebody pressed play.
    for verdict, count in (stats.get("imports") or {}).items():
        emit("imports_total", "counter",
             "Imports by DAT verification verdict.",
             int(count), {"verdict": verdict})

    return "\n".join(lines) + "\n"


# --- live log ---------------------------------------------------------------
#
# The Logs page used to show the event history and call it logs. This is the
# actual process log: a ring buffer fed by a logging.Handler, served with
# sequence numbers so the page can poll for "everything since 4172" and get
# a live tail out of plain polling -- no sockets, matching how the rest of
# the UI stays current.

class LogRing:
    """The last N log records, numbered.

    Not itself a logging.Handler -- `handler()` builds the real handler wired
    to this buffer. Kept separate so tests can drive the ring without
    touching global logging state.
    """

    SIZE = 1000

    def __init__(self, size: int = SIZE):
        import collections
        import threading
        self._records = collections.deque(maxlen=size)
        self._lock = threading.Lock()
        self._seq = 0

    def add(self, level: str, name: str, message: str, at: str = "") -> None:
        from datetime import datetime, timezone
        with self._lock:
            self._seq += 1
            self._records.append({
                "seq": self._seq,
                "at": at or datetime.now(timezone.utc)
                .isoformat(timespec="seconds"),
                "level": level,
                "name": name,
                "message": message,
            })

    def tail(self, since: int = 0, level: str = "", limit: int = 200) -> dict:
        """Records after `since`, oldest first, filtered to `level` and up."""
        import logging as _logging
        floor = getattr(_logging, (level or "DEBUG").upper(), _logging.DEBUG)
        with self._lock:
            rows = [r for r in self._records if r["seq"] > since]
            latest = self._seq
        rows = [r for r in rows
                if getattr(_logging, r["level"], _logging.DEBUG) >= floor]
        return {"items": rows[-limit:], "latest": latest}

    def handler(self) -> "logging.Handler":
        import logging as _logging

        ring = self

        class _RingHandler(_logging.Handler):
            def emit(self, record):
                try:
                    ring.add(record.levelname, record.name,
                             self.format(record))
                except Exception:   # a broken log line must not loop
                    pass

        h = _RingHandler()
        h.setFormatter(_logging.Formatter("%(message)s"))
        return h


# --- rate limiting ----------------------------------------------------------

#: Per-category limits, as (requests, seconds).
#:
#: Login is far tighter than the rest because it is the only endpoint where
#: guessing is the attack. Search is limited because each one fans out to
#: every configured indexer, so an unbounded caller does not hammer ROMarr --
#: it hammers somebody else's tracker, and gets the operator banned.
DEFAULT_LIMITS = {
    "login": (5, 60),
    "search": (30, 60),
    "download": (60, 60),
    "integration": (120, 60),
    "monitor": (240, 60),
    "covers": (240, 60),
    "general": (300, 60),
    "upload": (1024, 60),
    "assets": (10000, 60),
    "covers": (1200, 60),
}


class RateLimiter:
    """A fixed-window-per-key counter.

    Keyed on category *and* caller, never on category alone: a shared counter
    means one noisy script locks the operator out of their own UI, which is a
    denial of service the limiter introduced rather than prevented.
    """

    def __init__(self, limits: dict | None = None, clock=time.monotonic):
        self.limits = dict(limits or DEFAULT_LIMITS)
        self._clock = clock
        self._hits: dict[tuple[str, str], deque] = {}
        self._lock = threading.Lock()
        self._max_callers = 10000

    def check(self, category: str, caller: str = "") -> tuple[bool, int]:
        """(allowed, seconds until it would be allowed)."""
        limit, window = self.limits.get(category, self.limits["general"])
        key = (category, caller or "")
        now = self._clock()
        with self._lock:
            hits = self._hits.setdefault(key, deque())
            while hits and now - hits[0] >= window:
                hits.popleft()
            if len(hits) >= limit:
                return False, max(1, int(window - (now - hits[0])))
            hits.append(now)
            if len(self._hits) > self._max_callers:
                stale = [bucket for bucket, values in self._hits.items()
                         if not values or now - values[-1] >= self.limits.get(
                             bucket[0], self.limits["general"])[1]]
                for bucket in stale:
                    if len(self._hits) <= self._max_callers:
                        break
                    if bucket != key:
                        self._hits.pop(bucket, None)
                while len(self._hits) > self._max_callers:
                    first = next(iter(self._hits))
                    if first == key and len(self._hits) > 1:
                        first = next(bucket for bucket in self._hits
                                     if bucket != key)
                    self._hits.pop(first, None)
            return True, 0

    @staticmethod
    def category_for(path: str) -> str:
        path = str(path or "")
        if path.startswith("/api/v1/integration/"):
            return "integration"
        if path.startswith("/api/v1/manualimport/upload/"):
            return "upload"
        if path == "/api/v1/library/cover":
            return "covers"
        if "/login" in path:
            return "login"
        if "/assets/" in path or "/api/v1/asset" in path or "/api/v1/portal/proxy" in path:
            return "assets"
        if "/search" in path or "/release" in path or "/candidates" in path:
            return "search"
        if path == "/api/v1/downloads/monitor":
            return "monitor"
        if "/grab" in path or "/download" in path or "/queue" in path:
            return "download"
        return "general"


# --- backup and restore -----------------------------------------------------

#: Settings a backup must never contain.
#:
#: A backup is copied to another machine, emailed to somebody helping with a
#: problem, and committed to a private repo "just in case". Every one of those
#: is a place a plaintext qBittorrent password should not be, and a backup
#: that silently carries credentials is worse than no backup because it is
#: handled as though it were harmless.
from .settings_security import IDENTITY_KEYS as SECRET_KEYS, SECRET_FIELDS, redact_settings


def _strip_secrets(value):
    return redact_settings(value, mask="")


def _backup_settings(settings: dict) -> dict:
    """Exclude live update results, receipts, and notification history from configuration backups."""
    return {key: value for key, value in settings.items()
            if key not in ("_latest_version", "_preview_check") and not key.startswith("_update_")}


# Safe to export when encrypted state is enabled. Do not include free-text
# strings, nested records, URLs, or unknown/future settings. Plain booleans
# and bounded operational counts cannot be mistaken for connection secrets.
_PUBLIC_BACKUP_TYPES = {
    "allow_beta": bool,
    "allow_rom_hacks": bool,
    "blocklist_failed_downloads": bool,
    "collection_batch_interval_minutes": int,
    "hash_index": bool,
    "list_sync_interval_hours": int,
    "max_queue": int,
    "stalled_timeout_minutes": int,
}


def make_backup(settings: dict, *, include_secrets: bool = False, cipher=None) -> dict:
    """Build a restorable export; a protected credential export is always sealed."""
    body = _backup_settings(settings)
    if not include_secrets:
        if cipher is None:
            body = _strip_secrets(body)
        else:
            body = {key: value for key, value in body.items()
                    if type(value) is _PUBLIC_BACKUP_TYPES.get(key)
                    and (type(value) is bool or 0 <= value <= 2_147_483_647)}
    payload = {
        "kind": "romarr-backup",
        "version": 1,
        "created_at": int(time.time()),
        "contains_secrets": bool(include_secrets),
        "settings": body,
    }
    if cipher is not None and include_secrets:
        from .state_crypto import BACKUP_MARKER
        return {"kind": "romarr-sealed-backup", "version": 1,
                "contains_secrets": True, "encrypted": True,
                "contains_encryption_key": False,
                "sealed": cipher.seal(json.dumps(payload), BACKUP_MARKER)}
    if cipher is not None:
        payload["encrypted"] = False
        payload["contains_encryption_key"] = False
        payload["limited"] = True
    return payload


def read_backup(payload, *, cipher=None) -> tuple[dict, str]:
    """Open a backup; encrypted credentials require the original state key."""
    if isinstance(payload, (str, bytes)):
        payload = json.loads(payload)
    if isinstance(payload, dict) and payload.get("kind") == "romarr-sealed-backup":
        if cipher is None:
            raise ValueError("This encrypted backup requires ROMARR_ENCRYPT_STATE=1 and the original key.")
        if type(payload.get("version")) is not int or payload["version"] != 1:
            raise ValueError("Unsupported encrypted backup format.")
        from .state_crypto import BACKUP_MARKER
        payload = json.loads(cipher.open(payload.get("sealed"), BACKUP_MARKER))
    if not isinstance(payload, dict) or payload.get("kind") != "romarr-backup":
        raise ValueError("not a ROMarr backup")
    if payload.get("version", 1) != 1:
        raise ValueError("unsupported backup version")
    settings = payload.get("settings")
    if not isinstance(settings, dict):
        raise ValueError("backup contains no settings")
    warning = ""
    if not payload.get("contains_secrets"):
        if payload.get("limited"):
            warning = ("This protected export only contains basic preferences. "
                       "Connections and credentials were not exported or restored.")
        else:
            warning = ("This backup was taken without credentials. Download "
                       "clients, indexers and libraries will need their passwords "
                       "and API keys entered again.")
    settings = _backup_settings(settings)
    if type(payload.get("version")) is int and payload["version"] == 1:
        from .store import normalize_legacy_update_toggles

        disabled = normalize_legacy_update_toggles(settings)
        if disabled:
            note = "Invalid update settings were disabled: " + ", ".join(disabled) + "."
            warning = f"{warning} {note}".strip()
    return settings, warning


ENCRYPTED_BACKUP_KIND = "romarr-encrypted-backup"
_BACKUP_MAGIC = b"ROMBKUP1"
_BACKUP_KDF_ITERATIONS = 600_000
_BACKUP_MIN_KDF_ITERATIONS = 100_000
_BACKUP_MAX_KDF_ITERATIONS = 2_000_000
_BACKUP_MAX_CIPHERTEXT_SIZE = 64 * 1024 * 1024


def _backup_passphrase(passphrase: str) -> bytes:
    if not isinstance(passphrase, str):
        raise ValueError("backup passphrase must be between 16 and 4096 bytes")
    encoded = passphrase.encode("utf-8")
    if len(encoded) > 4096:
        raise ValueError("backup passphrase must be between 16 and 4096 bytes")
    if sum(not character.isspace() for character in passphrase) < 16:
        raise ValueError("backup passphrase must contain at least 16 non-whitespace characters")
    return encoded


def _derive_backup_key(passphrase: bytes, salt: bytes, iterations: int) -> bytes:
    return PBKDF2(passphrase, salt, dkLen=32, count=iterations,
                  hmac_hash_module=SHA256)


def encrypt_backup(settings: dict, passphrase: str) -> dict:
    """Return a portable, authenticated envelope containing every setting secret."""
    password = _backup_passphrase(passphrase)
    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(12)
    iteration_bytes = struct.pack(">I", _BACKUP_KDF_ITERATIONS)
    aad = _BACKUP_MAGIC + iteration_bytes + salt + nonce
    plaintext = json.dumps(make_backup(settings, include_secrets=True), separators=(",", ":")).encode("utf-8")
    if len(plaintext) > _BACKUP_MAX_CIPHERTEXT_SIZE - 16:
        raise ValueError("backup is too large to encrypt")
    cipher = AES.new(_derive_backup_key(password, salt, _BACKUP_KDF_ITERATIONS),
                     AES.MODE_GCM, nonce=nonce, mac_len=16)
    cipher.update(aad)
    encrypted, tag = cipher.encrypt_and_digest(plaintext)
    ciphertext = encrypted + tag
    return {
        "kind": ENCRYPTED_BACKUP_KIND,
        "version": 1,
        "cipher": "AES-256-GCM",
        "kdf": "PBKDF2-HMAC-SHA256",
        "iterations": _BACKUP_KDF_ITERATIONS,
        "salt": base64.b64encode(salt).decode("ascii"),
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
    }


def read_encrypted_backup(payload, passphrase: str) -> tuple[dict, str]:
    """Authenticate and restore an encrypted backup envelope."""
    if isinstance(payload, (str, bytes)):
        try:
            payload = json.loads(payload)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("not a ROMarr encrypted backup") from exc
    if not isinstance(payload, dict) or payload.get("kind") != ENCRYPTED_BACKUP_KIND or payload.get("version") != 1:
        raise ValueError("not a ROMarr encrypted backup")
    if payload.get("cipher") != "AES-256-GCM" or payload.get("kdf") != "PBKDF2-HMAC-SHA256":
        raise ValueError("unsupported encrypted backup format")
    iterations = payload.get("iterations")
    if isinstance(iterations, bool) or not isinstance(iterations, int) or not (_BACKUP_MIN_KDF_ITERATIONS <= iterations <= _BACKUP_MAX_KDF_ITERATIONS):
        raise ValueError("encrypted backup parameters are outside supported limits")
    try:
        salt = base64.b64decode(payload.get("salt", ""), validate=True)
        nonce = base64.b64decode(payload.get("nonce", ""), validate=True)
        ciphertext = base64.b64decode(payload.get("ciphertext", ""), validate=True)
    except (TypeError, ValueError) as exc:
        raise ValueError("encrypted backup is malformed") from exc
    if len(salt) != 16 or len(nonce) != 12 or not 16 <= len(ciphertext) <= _BACKUP_MAX_CIPHERTEXT_SIZE:
        raise ValueError("encrypted backup parameters are outside supported limits")
    password = _backup_passphrase(passphrase)
    aad = _BACKUP_MAGIC + struct.pack(">I", iterations) + salt + nonce
    try:
        cipher = AES.new(_derive_backup_key(password, salt, iterations),
                         AES.MODE_GCM, nonce=nonce, mac_len=16)
        cipher.update(aad)
        plaintext = cipher.decrypt_and_verify(ciphertext[:-16], ciphertext[-16:])
        backup = json.loads(plaintext)
    except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("passphrase is incorrect or the encrypted backup is damaged") from exc
    settings, warning = read_backup(backup)
    if not backup.get("contains_secrets"):
        raise ValueError("encrypted backup does not contain credentials")
    return settings, warning


# --- export -----------------------------------------------------------------

def to_csv(rows: list[dict], columns: list[str] | None = None) -> str:
    """CSV via the stdlib writer, never string joining.

    Game titles contain commas, quotes and the occasional newline --
    "Ratchet & Clank: Up Your Arsenal", "Bust-A-Move '99" -- and hand-rolled
    CSV corrupts exactly those rows while looking correct for everything else.
    `\\r\\n` because that is what RFC 4180 says and what spreadsheets expect.
    """
    columns = columns or sorted({k for row in rows for k in row})
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=columns, extrasaction="ignore",
                            lineterminator="\r\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({c: row.get(c, "") for c in columns})
    return out.getvalue()


def from_csv(text: str) -> list[dict]:
    return [dict(row) for row in csv.DictReader(io.StringIO(text or ""))]
