"""Headless Chromium, for the sites whose download is not a URL.

Most ROM sites hand out a link and `requests` fetches it. A few do not: the
file is behind a form POST carrying a per-render token, or behind a link that
only exists once the page's own JavaScript has run. Vimm's Lair is the case
that made this necessary -- its download is a POST to `dl3.vimm.net` carrying
a `mediaId`, and the GET-shaped URL two catalogues list for it has never
worked, because it was guessed rather than observed.

The honest way to fetch from a site like that is to *be* on the page. This
module opens the real page, finds the real download control, and clicks it.
Every header that goes out -- `Referer` above all -- is one the browser
genuinely produced because the browser genuinely was there. That is the whole
point of the module and the reason it exists rather than a hand-forged header:
a `Referer` claiming a page you never loaded is a lie about where a request
came from, and this is the same request without the lie.

WHAT THIS DELIBERATELY DOES NOT DO
----------------------------------
It is not a bot-detection bypass, and none of the following will be added to
it:

  * solving or answering CAPTCHAs
  * defeating a Cloudflare (or any other) challenge -- when one is detected
    the fetch is REFUSED, by name, and reported to the operator
  * spoofing headers to misrepresent where a request came from
  * stealth plugins, fingerprint spoofing, or patching `navigator.webdriver`
  * signing in anywhere the operator has not been able to sign in themselves

A site that cannot be downloaded from without one of those is a site this
backend reports as unavailable, with the reason, and its plugin stays
catalogue-only. That is a complete answer, not a gap to be closed later.
`tests/test_site_downloader.py` asserts the absence of the evasion machinery,
so the guarantee fails the build rather than eroding quietly.

THE DRIVER IS OPTIONAL
----------------------
`playwright` is imported lazily and never at module import, the same way ROM
Hub treats `pyseccomp`: the application starts without importing browser
runtime code, and a missing browser dependency is reported by the browser lane
instead of raising an ImportError somewhere far from the cause.
"""

from __future__ import annotations

import ipaddress
import logging
import os
import shutil
from pathlib import Path
from urllib.parse import urlsplit

log = logging.getLogger(__name__)

# Chromium's process sandbox is mandatory for untrusted pages. Local launches
# need a non-root account and a kernel/container that permits its sandbox.
LAUNCH_ARGS = ("--disable-dev-shm-usage",)

STATUS_CONNECT_MS = 10_000
FETCH_CONNECT_MS = 30_000

#: Text that means the page in front of us is a challenge rather than the
#: page we asked for. Finding any of these ends the fetch: the answer to a
#: challenge is to stop, not to try harder.
CHALLENGE_MARKERS = (
    "cf_chl_opt",                 # Cloudflare's challenge bootstrap object
    "cf-browser-verification",
    "challenge-platform",
    "just a moment...",           # Cloudflare's interstitial title
    "checking your browser",
    "enable javascript and cookies to continue",
    "g-recaptcha",
    "recaptcha/api.js",
    "hcaptcha.com",
    "cf-turnstile",
    "captcha-delivery.com",       # DataDome
)

#: The control to click when the plugin does not name one. Ordered from the
#: most specific honest signal to the least: a form whose action is a download
#: beats a link that merely mentions the word.
DEFAULT_CONTROLS = (
    "form[action*='download'] button, form[action*='download'] input[type=submit]",
    "form#dl_form button, form#dl button",
    "a[href*='download']",
    "button#download, a#download",
)

#: How the plugin names its control, carried on the URL fragment. A fragment
#: is the one part of a URL that never reaches the server, so putting the
#: instruction there cannot leak into someone's access log or change the
#: request the site receives.
CONTROL_FRAGMENT = "romarr-click="


class Unavailable(RuntimeError):
    """The browser lane is not usable here, and why."""


class Refused(RuntimeError):
    """A challenge or a login stands between us and the file.

    Distinct from Unavailable because the fix is different and neither one is
    a bug: Unavailable means install something, Refused means this site is not
    ours to download from.
    """


def _playwright():
    """Import the driver, or say precisely what is missing.

    Deferred rather than top-level so `import romarr.app` does not pay the
    driver's import cost unless browser acquisition is used.
    """
    if os.environ.get("ROMARR_ANDROID") == "1":
        raise Unavailable("Headless Browser is not bundled with the Android app. Connect to a ROMarr server with browser support.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as err:
        if _is_musl():
            raise Unavailable(
                "Playwright cannot be installed in this Alpine (musl) image; "
                "its Python wheels need glibc. Use "
                "ghcr.io/snapetech-org/romarrng:latest, which includes "
                "Playwright and Chromium."
            ) from err
        raise Unavailable(
            "the Playwright driver is not installed -- install the project "
            "requirements and run `python -m playwright install --with-deps chromium`"
        ) from err
    return sync_playwright


def _is_musl() -> bool:
    """Whether this interpreter runs on musl libc, as in Alpine Linux."""
    import glob
    return bool(glob.glob("/lib/ld-musl-*")
                or glob.glob("/usr/lib/ld-musl-*"))


def split_control(url: str) -> tuple[str, str]:
    """Separate a page URL from the control the plugin wants clicked.

    Returns (url, control). The control rides in the fragment because that is
    the only part of a URL guaranteed never to be sent: `#romarr-click=` is an
    instruction to this module, and it must not become part of the request the
    site sees.
    """
    head, sep, fragment = url.partition("#")
    if sep and fragment.startswith(CONTROL_FRAGMENT):
        return head, fragment[len(CONTROL_FRAGMENT):]
    return url, ""


def _open(pw, endpoint: str, *, downloads_path: str = "", timeout_ms: int = FETCH_CONNECT_MS):
    """Open a browser with bounded connection time and safe endpoint handling."""
    if not endpoint:
        options = {"headless": True, "chromium_sandbox": True,
                   "args": list(LAUNCH_ARGS), "timeout": timeout_ms}
        if downloads_path:
            options["downloads_path"] = downloads_path
        return pw.chromium.launch(**options)
    parsed = urlsplit(endpoint)
    if parsed.scheme not in {"ws", "wss", "http", "https"}:
        raise ValueError("Browser endpoint must use WebSocket or HTTP transport")
    if not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Browser endpoint must have a host and no URL credentials")
    try:
        loopback = ipaddress.ip_address(parsed.hostname).is_loopback
    except ValueError:
        loopback = parsed.hostname.rstrip(".").lower() == "localhost"
    allow_insecure = os.environ.get(
        "ROMARR_ALLOW_INSECURE_BROWSER_ENDPOINTS", ""
    ).strip().lower() in {"1", "true", "yes", "on"}
    if parsed.scheme in {"ws", "http"} and not loopback and not allow_insecure:
        raise ValueError(
            "Remote browser endpoints must use TLS; set "
            "ROMARR_ALLOW_INSECURE_BROWSER_ENDPOINTS=true only on an "
            "isolated trusted network if TLS cannot be configured")
    websocket = parsed.scheme in {"ws", "wss"}
    try:
        if websocket:
            return pw.chromium.connect(endpoint, timeout=timeout_ms)
        return pw.chromium.connect_over_cdp(endpoint, timeout=timeout_ms)
    except Exception as err:
        protocol = "Playwright WebSocket" if websocket else "Chromium CDP"
        kind = type(err)
        timed_out = kind.__name__ == "TimeoutError"
        if not timed_out and websocket and kind.__name__ == "Error":
            timed_out = (kind.__module__ == "playwright._impl._errors"
                         and str(err) == f"Timeout {timeout_ms}ms exceeded")
        outcome = "connection timed out" if timed_out else "connection failed"
        raise Unavailable(
            f"{protocol} {outcome}. Check that the remote browser is running "
            "and that Browser Host uses the correct transport.") from None

def availability(endpoint: str = "") -> tuple[bool, str]:
    """Whether a browser can be driven from here, and why not when it cannot.

    Called by the status page and by `reachable()`, so it answers rather than
    raises: "browser mode is not configured" is a thing to display next to a
    fix, and an exception three layers down is not.
    """
    try:
        sync_playwright = _playwright()
    except Unavailable as err:
        return False, str(err)
    try:
        with sync_playwright() as pw:
            browser = _open(pw, endpoint, timeout_ms=STATUS_CONNECT_MS)
            version = browser.version
            browser.close()
            return True, (f"connected to chromium {version}" if endpoint
                          else f"chromium {version}")
    except Unavailable as err:
        return False, str(err)
    except Exception as err:
        if endpoint:
            return False, "Could not check the remote browser. Verify the remote browser and Browser Host."
        # Local launch errors still show installation issues, such as missing
        # browser binaries and OS dependencies.
        return False, f"{type(err).__name__}: {err}"


def _challenge_in(text: str) -> str:
    lowered = (text or "").lower()
    for marker in CHALLENGE_MARKERS:
        if marker in lowered:
            return marker
    return ""


def _refuse_if_challenged(page, response) -> None:
    """Stop if what loaded is a challenge rather than the page.

    Read from the rendered content, not the status code: Cloudflare's managed
    challenge is served as a 403 on some sites and a 200 on others, so the
    status alone both misses it and cries wolf.
    """
    try:
        body = page.content()
    except Exception:
        body = ""
    marker = _challenge_in(body)
    if marker:
        raise Refused(
            f"the site answered with a bot challenge ({marker}); ROMarr does "
            "not defeat challenges, so this site cannot be downloaded from"
        )
    status = getattr(response, "status", 200) if response is not None else 200
    if status in (401, 403):
        raise Refused(
            f"the page itself answered HTTP {status} -- it is behind a login "
            "or a block, not a download control"
        )


def _click_target(page, control: str):
    """The element the plugin means, or the first ordinary download control.

    A plugin that knows its own site names its control. One that does not gets
    the ladder, which is deliberately short: guessing wildly at what to click
    on somebody's page is how an automated browser ends up pressing "delete".
    """
    if control.startswith("text:"):
        return page.get_by_text(control[5:], exact=False).first
    if control.startswith("css:"):
        return page.locator(control[4:]).first
    if control:
        return page.locator(control).first
    for selector in DEFAULT_CONTROLS:
        found = page.locator(selector).first
        try:
            if found.count():
                return found
        except Exception:
            continue
    raise Refused(
        "no download control found on the page -- the plugin must name one "
        f"with #{CONTROL_FRAGMENT}css:<selector>"
    )


def declared_user_agent(browser, token: str) -> str | None:
    """The browser's real User-Agent with ROMarr's token appended.

    Appended rather than replaced, on purpose. Replacing it hides that this is
    Chromium, which breaks sites that branch on the engine and edges towards
    misrepresenting the client; leaving the token off hides that the visit is
    automated at all. Both are true, so both are declared -- an operator
    reading their access log should be able to tell exactly what visited them.

    Learned from a blank page rather than hard-coded, because a pinned UA
    string becomes a lie about the version the moment Chromium updates.
    None when it cannot be read: the browser's own header is a better answer
    than a guess.
    """
    if not token:
        return None
    try:
        probe = browser.new_context()
        try:
            base = probe.new_page().evaluate("navigator.userAgent")
        finally:
            probe.close()
    except Exception as err:
        log.warning("could not read the browser's User-Agent: %s",
                    type(err).__name__)
        return None
    return f"{base} {token}" if base else None


def fetch(page_url: str, destination: Path, *, control: str = "",
          endpoint: str = "", ua_token: str = "", timeout: int = 120,
          remote_dir: str = "", path_mappings=(), client_id: str = "",
          allowed=None) -> Path:  # noqa: C901
    """Open the page, click the real control, keep what the browser downloads.

    `destination` is a directory. The saved file keeps the name the site gave
    it, because that name is metadata -- "Contra (USA).zip" tells the importer
    and the DAT check things a generated name does not.

    `allowed(url) -> (bool, reason)` is checked a second time, against the URL
    the download actually came from. The caller already cleared the *page*,
    but a click routinely lands on a different host -- Vimm's vault pages
    allow everything while every one of its dl2/dl3 file mirrors serves
    `Disallow: /`. Checking only the page means arriving at a forbidden host
    while believing the visit was polite, which is worse than not checking at
    all: the refusal is what makes the promise true, and it has to be made
    where the bytes are.

    Raises Unavailable when there is no browser to drive and Refused when
    there is one and the site is not ours to take from.
    """
    sync_playwright = _playwright()
    url, fragment_control = split_control(page_url)
    control = control or fragment_control
    destination = Path(destination)
    from .safe_files import directory_fd
    with directory_fd(destination, create=True):
        pass

    import tempfile
    with tempfile.TemporaryDirectory(prefix=".romarr-browser-", dir=destination) as temporary:
        with sync_playwright() as pw:
            browser = _open(pw, endpoint, downloads_path=temporary,
                                timeout_ms=min(timeout * 1000, FETCH_CONNECT_MS))
            try:
                context = browser.new_context(
                    accept_downloads=True,
                    # Declared, not disguised: see declared_user_agent.
                    user_agent=declared_user_agent(browser, ua_token),
                )
                page = context.new_page()
                response = page.goto(url, wait_until="domcontentloaded",
                                     timeout=timeout * 1000)
                _refuse_if_challenged(page, response)

                target = _click_target(page, control)
                with page.expect_download(timeout=timeout * 1000) as pending:
                    target.click()
                download = pending.value
                if allowed is not None:
                    landed = getattr(download, "url", "") or ""
                    ok, why = allowed(landed) if landed else (True, "")
                    if not ok:
                        download.cancel()
                        raise Refused(
                            f"the page was ours to open but the download comes "
                            f"from {landed or 'another host'}, which is not: {why}")
                saved = _keep(download, destination, Path(temporary), remote_dir,
                              path_mappings, local_browser=not endpoint,
                              client_id=client_id)
                context.close()
                return saved
            finally:
                browser.close()


def _keep(download, destination: Path, staging_directory: Path,
          remote_dir: str, path_mappings, *, local_browser: bool = False,
          client_id: str = "") -> Path:
    """Put the downloaded file where ROMarr can import it.

    A local launch exposes its downloaded path directly. `save_as` covers the
    secure Playwright server, which streams the finished artifact back over
    its own socket.

    It cannot cover the third. A bare `--remote-debugging-port` Chromium on
    another host was told to save into a path on THIS machine, so it made
    that path on its own disk and the file is over there. That is recoverable
    only if the two share a directory, which is what `remote_dir` declares --
    translated with the same mapping table the download clients already use.
    Without one there is no way to move the bytes, and saying so beats a
    FileNotFoundError raised from inside somebody else's driver.
    """
    from .safe_files import atomic_file, relative_parts, source_file
    from .limits import Budget, limit
    name = download.suggested_filename or "download.bin"
    if len(relative_parts(name)) != 1:
        raise Refused("browser supplied an unsafe download filename")
    target = destination / name
    # Keep browser downloads on the configured download volume. They can be
    # much larger than a container's bounded /tmp, and this private directory
    # is removed after the bounded, descriptor-relative publication completes.
    staged = staging_directory / "download"
    if local_browser:
        try:
            local = Path(download.path())
        except Exception as err:
            raise Unavailable("local browser artifact is unavailable") from err
    else:
        try:
            download.save_as(str(staged))
            local = staged
        except Exception as err:
            if not remote_dir:
                raise Unavailable("browser artifact is unavailable; configure a shared remote download directory") from err
            from .library import map_remote_path
            try:
                reported = download.path()
            except Exception:
                reported = os.path.join(remote_dir, name)
            local = Path(map_remote_path(str(reported), path_mappings, client_id=client_id))
    maximum = limit("ROMARR_MAX_DOWNLOAD_BYTES", 16 * 1024**3)
    with source_file(local) as source:
        if os.fstat(source.fileno()).st_size > maximum:
            raise Refused("browser download exceeds size limit")
        return atomic_file(destination, target, lambda output: Budget(maximum).copy(source, output))
