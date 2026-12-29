#!/usr/bin/env bash
# Stage code AND dependencies while the old process runs. Stop only to migrate
# state and switch a single symlink. Every post-stop failure restores the old unit.
set -euo pipefail
REPO="${REPO:-snapetech-org/ROMarrNG}"
ROOT="${ROOT:-/opt/romarr}"
UNIT="${UNIT:-/etc/systemd/system/romarr.service}"
DATA="${DATA:-/var/lib/romarr}"
CONF="${CONF:-/etc/romarr}"
die() { echo "$*" >&2; exit 1; }
version_at() {
  if [[ -f "$1/romarr/_version.py" ]]; then
    sed -n 's/^__version__ = "\([0-9][0-9A-Za-z.+-]*\)"$/\1/p' "$1/romarr/_version.py"
  else
    sed -n 's/^VERSION = "\(.*\)"/\1/p' "$1/romarr/app.py" 2>/dev/null | head -1
  fi
}

[[ $EUID -eq 0 && -d "$ROOT" ]] || { echo 'Run as root on an installed container.' >&2; exit 1; }
[[ "$REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]]
[[ ! -L "$ROOT/.romarr-lxc-update.lock" ]] || die "The update lock path is unsafe."
exec 9>>"$ROOT/.romarr-lxc-update.lock"
flock -n 9 || die "Another ROMarr update is running."
[[ ! -L "$ROOT/.romarr-lxc-import.lock" ]] || die "The manual import lock path is unsafe."
exec 8>>"$ROOT/.romarr-lxc-import.lock"
flock -n 8 || die "Wait for manual imports to finish before updating."
[[ ! -e "$ROOT/.romarr-lxc-recovery" && ! -L "$ROOT/.romarr-lxc-recovery" ]] \
  || die "An interrupted ROMarr update needs recovery."

install -d -m 0755 "$ROOT/releases"
STAGE=$(mktemp -d "$ROOT/releases/release-XXXXXXXX")
WORK=$(mktemp -d)
CONFIGURED=0
STOPPED=0
SWITCHED=0
OLD=$(readlink -f "$ROOT/current" 2>/dev/null || true)
[[ -d "$OLD" ]] || OLD="$ROOT"
BEFORE=$(version_at "$OLD")
cp -a "$UNIT" "$WORK/romarr.service"
install_marker() {
  if [[ "$UNIT" != /etc/systemd/system/romarr.service ]]; then return; fi
  # Add the same install marker as a fresh LXC install without replacing
  # the existing service unit or its operator settings.
  install -d -m 0755 /etc/systemd/system/romarr.service.d
  MARKER_TMP=$(mktemp /etc/systemd/system/romarr.service.d/.install-method.XXXXXXXX)
  printf '%s\n' '[Service]' 'Environment=ROMARR_INSTALL_METHOD=lxc' > "$MARKER_TMP"
  chmod 0644 "$MARKER_TMP"
  mv -f -- "$MARKER_TMP" /etc/systemd/system/romarr.service.d/10-romarr-install-method.conf
  systemctl daemon-reload
}
cleanup() {
  result=$?
  trap - EXIT
  if (( result != 0 && STOPPED )); then
    systemctl stop romarr || true
    if (( SWITCHED )); then ln -s "$OLD" "$ROOT/.rollback-current"; mv -Tf "$ROOT/.rollback-current" "$ROOT/current"; fi
    # A migrated install keeps the new unprivileged unit and live state path;
    # only the code/venv symlink rolls back. Before migration completes use
    # the untouched previous unit.
    if (( ! CONFIGURED )); then cp -a "$WORK/romarr.service" "$UNIT"; fi
    systemctl daemon-reload
    systemctl start romarr || true
    echo 'Update failed; rolling back code and dependencies. Current state was preserved.' >&2
  fi
  rm -rf "$WORK"
  if (( ! SWITCHED )); then rm -rf "$STAGE"; fi
  exit "$result"
}
trap cleanup EXIT
# Any API/rate-limit/network error fails closed. Main is never an implicit fallback.
if [[ -n "${ROMARR_UPDATE_REF:-}" ]]; then
  [[ "$ROMARR_UPDATE_REF" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]
  REF="$ROMARR_UPDATE_REF"
else
  curl --proto '=https' --proto-redir '=https' --fail --silent --show-error --max-time 60 "https://api.github.com/repos/${REPO}/releases/latest" > "$WORK/release.json"
  REF=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["tag_name"])' "$WORK/release.json")
  [[ "$REF" =~ ^v[0-9][A-Za-z0-9._-]*$ ]]
fi
curl --proto '=https' --proto-redir '=https' --fail --silent --show-error --location --max-time 300 "https://github.com/${REPO}/archive/$REF.tar.gz" -o "$WORK/release.tar.gz"
tar -xzf "$WORK/release.tar.gz" -C "$STAGE" --strip-components=1 --no-same-owner
[[ -f "$STAGE/romarr/auth.py" && -f "$STAGE/requirements.lock" && -f "$STAGE/proxmox/install/configure-service.sh" ]]
rom_hub_spec=""
for pin_file in "$STAGE/locks/alpine-runtime.in" "$STAGE/Dockerfile"; do
  [[ -f "$pin_file" ]] || continue
  rom_hub_spec=$(sed '/^[[:space:]]*#/d' "$pin_file" | grep -om1 "rom-hub @ https[:]//[^\"[:space:]]*" || true)
  [[ -n "$rom_hub_spec" ]] && break
done
if [[ -z "$rom_hub_spec" ]]; then
  echo "No supported ROM Hub pin found in locks/alpine-runtime.in or Dockerfile." >&2
  exit 1
fi
python3 -m venv "$STAGE/.venv"
"$STAGE/.venv/bin/pip" install --require-hashes -r "$STAGE/requirements-build.lock"
"$STAGE/.venv/bin/pip" install --no-build-isolation --require-hashes -r "$STAGE/requirements.lock" "$rom_hub_spec"
(cd "$STAGE" && .venv/bin/python -c 'import romarr.app, rom_hub')
if [[ "$REF" =~ ^v[0-9][A-Za-z0-9.+-]*$ ]]; then
  printf '__version__ = "%s"\n' "${REF#v}" > "$STAGE/romarr/_version.py"
fi
AFTER=$(version_at "$STAGE")
# Custom backends are preserved by configure-service.sh, outside the release tree.
# Backup happens AFTER the service stops; never restore stale live-state copies.
install_marker
systemctl stop romarr
STOPPED=1
BACKUP="$ROOT/backups/$(date +%s)-$$"
install -d -m 0700 "$BACKUP"
for state in "$ROOT/romarr.json" "$DATA/romarr.json" "$CONF/romarr.env" "$ROOT/.env"; do
  if [[ -f "$state" ]]; then cp -a --parents "$state" "$BACKUP/"; fi
done
for base in "$ROOT" "$DATA"; do
  for state in "$base/romarr-catalog.sqlite3" "$base/"*.library-metadata.sqlite3; do
    [[ -f "$state" ]] || continue
    cp -a --parents "$state" "$BACKUP/"
    for suffix in -journal -wal -shm; do
      [[ ! -f "$state$suffix" ]] || cp -a --parents "$state$suffix" "$BACKUP/"
    done
  done
done
ln -s "$STAGE" "$ROOT/.next-current"
mv -Tf "$ROOT/.next-current" "$ROOT/current"
SWITCHED=1
ROOT="$ROOT" DATA="$DATA" CONF="$CONF" UNIT="$UNIT" bash "$STAGE/proxmox/install/configure-service.sh"
CONFIGURED=1
systemctl start romarr
for _ in $(seq 1 20); do
  if (cd "$ROOT/current" && ROMARR_ENV_FILE="$CONF/romarr.env" .venv/bin/python -c 'import os, shlex; from pathlib import Path; from romarr.healthcheck import check
for line in Path(os.environ["ROMARR_ENV_FILE"]).read_text().splitlines():
 if line.strip() and not line.lstrip().startswith("#") and "=" in line:
  k,v=line.split("=",1); parts=shlex.split(v); os.environ[k]=parts[0] if parts else ""
check()') 2>/dev/null; then
    echo "ROMarrNG $AFTER (was $BEFORE; ref $REF) is healthy. Previous build: $OLD; stopped-state backup: $BACKUP"
    exit 0
  fi
  sleep 2
done
echo 'New service did not pass its health check.' >&2
exit 1
