"""The rendered page, as a browser reads it rather than as the source spells it."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path

from romarr.ui import page, steam_result_page


class _InlineScriptParser(HTMLParser):
    """Collect script contents with the browser-tolerant HTML parser."""

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts: list[str] = []
        self._current_script: list[str] | None = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "script":
            self._current_script = []

    def handle_data(self, data):
        if self._current_script is not None:
            self._current_script.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "script" and self._current_script is not None:
            self.scripts.append("".join(self._current_script))
            self._current_script = None


def _inline_scripts(html: str) -> list[str]:
    parser = _InlineScriptParser()
    parser.feed(html)
    parser.close()
    return parser.scripts


class _RenderedTextParser(HTMLParser):
    """Collect rendered text without treating tag-like content as markup."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._inside_hidden_tag = 0

    def handle_starttag(self, tag, attrs):
        if tag.lower() in {"script", "style"}:
            self._inside_hidden_tag += 1

    def handle_endtag(self, tag):
        if tag.lower() in {"script", "style"} and self._inside_hidden_tag:
            self._inside_hidden_tag -= 1

    def handle_data(self, data):
        if not self._inside_hidden_tag:
            self.parts.append(data)


def _text(html: str) -> str:
    """Tags stripped -- what a reader actually sees."""
    parser = _RenderedTextParser()
    parser.feed(html)
    parser.close()
    return "".join(parser.parts)


def test_inline_script_extraction_handles_browser_tolerated_end_tags():
    assert _inline_scripts("<SCRIPT>inline</sCrIpT >") == ["inline"]
    assert _inline_scripts("<script>inline</script\t\n bar>") == ["inline"]
    assert _inline_scripts("<scripture>not inline</scripture>") == []


def test_the_brand_reads_romarr():
    """The brand is split across an element boundary so "arr" can carry the
    accent colour: `Rom<span>arr</span>`. That is exactly why the rename from
    Rommarr missed it, and why grepping the source for the old name finds
    nothing -- neither half contains it, only the rendering does.

    So this asserts on rendered text. A test against the source would have
    passed on the broken version.
    """
    html = page()
    brand = re.search(r'<div id="brand">(.*?)</div>', html, re.S)
    assert brand, "the page no longer has a brand element"
    assert _text(brand.group(1)).strip() == "ROMarr"


def test_settings_exposes_catalog_backup_and_reviewed_frontend_import():
    html = page()
    for marker in ("/api/v1/backup/catalog", "Download inventory and jobs database",
                   "fe-import-preview", "fe-import-commit",
                   "Relative path prefix", "Apply preview"):
        assert marker in html, marker


def test_the_old_name_appears_nowhere_a_user_can_read_it():
    assert "Rommarr" not in _text(page())


def test_the_document_title_is_the_product_name():
    assert re.search(r"<title>ROMarr</title>", page())


def test_interface_language_name_is_localized_and_fallback_content_stays_english():
    html = page()
    selector = re.search(
        r'<label[^>]*for="interface-language"[^>]*>.*?</label>\s*'
        r'(<select id="interface-language"[^>]*>.*?</select>)',
        html,
        re.S,
    )
    assert selector, "the language picker needs its visible associated label"
    assert 'aria-label="Interface language"' not in selector.group(1)
    assert 'value="ar"' in selector.group(1)
    assert '<html lang="en">' in html
    assert "document.documentElement.lang=language;" in html
    assert "document.documentElement.dir=ROMarrI18n.isRTL(language,UI_CATALOG)?'rtl':'ltr'" in html
    assert "el.dir=translated&&ROMarrI18n.isRTL(language,UI_CATALOG)?'rtl':'ltr'" in html
    assert "el.lang=translated?language:'en'" in html


def test_library_and_search_labels_cover_selectable_interface_languages():
    from romarr.ui import UI_LABELS, UI_SOURCE_TO_ID

    html = page()
    selector = re.search(r'<select id="interface-language"[^>]*>(.*?)</select>', html, re.S)
    assert selector
    selectable = set(re.findall(r'<option value="([^"]+)"', selector.group(1))) - {"en", "system"}
    for label in ("On disk & catalogued", "Any source", "Enter a game name"):
        assert selectable <= UI_LABELS[label].keys(), f"{label} is missing translations"
    assert f"if(!game){{toastLabel('{UI_SOURCE_TO_ID['Enter a game name']}');return;}}" in html


def test_interface_catalog_covers_every_locale_and_placeholder():
    from romarr.ui import UI_LABELS

    html = page()
    selector = re.search(r'<select id="interface-language"[^>]*>(.*?)</select>', html, re.S)
    assert selector
    locales = set(re.findall(r'<option value="([^"]+)"', selector.group(1))) - {"en", "system"}
    assert locales == {
        "es", "es-419", "zh-Hans", "hi", "de", "ja", "fr", "fr-CA", "pt-BR", "ar",
        "ko", "zh-Hant", "vi", "id", "az", "bg", "bn", "cs", "da", "fa", "he",
        "hu", "it", "kk", "ms", "nb", "nl", "pl", "pt-PT", "ru", "sv", "th",
        "tr", "uk", "uz",
    }
    assert "typeof value==='string'&&value?value:source" in html

    for source, translations in UI_LABELS.items():
        assert set(translations) == locales, f"{source} has incomplete locale coverage"
        source_placeholders = sorted(re.findall(r"\{([A-Za-z][A-Za-z0-9_]*)\}", source))
        for locale, translated in translations.items():
            forms = translated["forms"] if isinstance(translated, dict) else {"other": translated}
            required_placeholders = set(source_placeholders)
            if isinstance(translated, dict):
                required_placeholders.discard(translated["argument"])
            for form, text in forms.items():
                assert isinstance(text, str) and text.strip(), (source, locale, form)
                translated_placeholders = set(
                    re.findall(r"\{([A-Za-z][A-Za-z0-9_]*)\}", text)
                )
                assert required_placeholders <= translated_placeholders <= set(source_placeholders), (
                    source, locale, form
                )


def test_static_localization_helper_sources_exist_in_every_catalog():
    from romarr.ui import UI_LABELS, UI_SOURCE_TO_ID

    source = (Path(__file__).parents[1] / "romarr" / "ui.py").read_text(
        encoding="utf-8"
    )
    call = re.compile(
        r"\b(?:interfaceMarkup|interfaceTemplateMarkup|toastLabel|toastMessage|"
        r"confirmMessage|promptMessage|messageInfo)\(\s*"
        r"(?:\"((?:\\.|[^\"\\])*)\"|'((?:\\.|[^'\\])*)'|`((?:\\.|[^`\\])*)`)",
        re.S,
    )
    referenced = {
        re.sub(
            r"\{\{([A-Za-z][A-Za-z0-9_]*)\}\}",
            r"{\1}",
            next(group for group in match.groups() if group is not None),
        )
        for match in call.finditer(source)
    }
    known = set(UI_LABELS) | set(UI_SOURCE_TO_ID.values())
    assert referenced <= known, sorted(referenced - known)


def test_localization_catalog_rejects_duplicate_source_keys():
    catalog = Path(__file__).parents[1] / "romarr" / "ui-labels.json"

    def unique_object(pairs):
        out = {}
        for key, value in pairs:
            assert key not in out, f"duplicate localization source key: {key}"
            out[key] = value
        return out

    json.loads(catalog.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def test_backend_explanations_and_validation_errors_reach_localized_sinks():
    from romarr.ui import UI_LABELS

    root = Path(__file__).parents[1]
    ui = (root / "romarr" / "ui.py").read_text(encoding="utf-8")
    selection = (root / "romarr" / "selection.py").read_text(encoding="utf-8")
    collections = (root / "romarr" / "collections.py").read_text(encoding="utf-8")
    catalogue = (root / "romarr" / "catalogue.py").read_text(encoding="utf-8")
    app = (root / "romarr" / "app.py").read_text(encoding="utf-8")
    library = (root / "romarr" / "library.py").read_text(encoding="utf-8")
    sniff = (root / "romarr" / "sniff.py").read_text(encoding="utf-8")
    profiles = (root / "romarr" / "profiles.py").read_text(encoding="utf-8")

    required = {
        "seeders: {count}",
        "no seeders on a public tracker",
        "no seeders (private tracker, often temporary)",
        "title does not match {title}",
        "blocklisted: {reason}",
        "region {region}",
        "region {region} is {rank} of {count} in your preference",
        "region {region} is {rank} of {count} in your preference; it is the parent dump",
        "no dump matched your preferred regions, so the set keeps this one rather than losing the game",
        "unknown platform: {platform}",
        "search failed: {error}",
        "No usable release was found. Checked results: {count}.",
        "no such queue item",
        "that search has expired -- run it again",
        "release offers no usable download link",
        "could not tell which platform this belongs to; choose one",
        "{path} does not exist",
        "no {platform} ROM found; candidate count: {count}.",
        "already in the library",
        "unsafe game directory",
        "unsafe or duplicate game file",
        "game import failed: {error}",
        "download path does not exist in this container: {path}. Mount the download client's completed directory at that exact path, or add a remote path mapping under Settings -> Media Management.",
        "two files in this download are both called {name} ({first} and {second}); refusing to guess which one the game needs",
        "slug must be lower-case words joined by hyphens, e.g. my-plugin",
        "name is required",
        "description is required -- it is what somebody reads before deciding to run your code",
        "declare at least one capability, or nothing will ever call the plugin",
        "repository: no URL given",
        "repository: must be https -- plain http lets anyone on the network choose what code you run",
        "repository: no host in the URL",
        "repository: {host} is not an allowed source. Allowed: {allowed}. Add it under Settings if you host your own forge.",
        "repository: that is a host, not a repository",
        "iNES header (NES\\x1a)",
        "Nintendo 64 magic, {order}",
        "Nintendo logo at 0x104, CGB flag set",
        "Nintendo logo at 0x104",
        "Nintendo logo at 0x04",
        "SEGA console name at 0x100",
        "TMR SEGA signature at {offset} (Master System or Game Gear)",
        "ATARI7800 header",
        "LYNX header",
        "Wii disc magic at 0x18",
        "GameCube disc magic at 0x1c",
        "{format} compressed disc image (GameCube or Wii)",
        "Sega CD boot header at {offset}",
        "Saturn boot header at {offset}",
        "Dreamcast boot header at {offset}",
        "3DO opera filesystem header",
        "ISO9660 with a PLAYSTATION volume identifier (PlayStation or PS2)",
        "{reason} — confirmed by the header",
        "{reason} — chosen over {count} platforms sharing this extension",
        "{empty} of {sampled} sampled regions are empty, including the start — the file has its full size ({size} MB) and almost no content, which is what an interrupted download leaves behind",
        "blocked by the operator",
        "release profile prefers {term}",
        "excluded by release profile ({term})",
        "missing a required term ({term})",
    }
    assert required <= UI_LABELS.keys(), sorted(required - UI_LABELS.keys())
    assert "r.reasons.map(searchReasonMarkup)" in ui
    assert "collectionReasonMarkup(t.why)" in ui
    assert "appMessageMarkup(i.detail)" in ui
    assert "problems.map(appMessageMarkup)" in ui
    assert "no usable release among (\\d+) result\\(s\\)" in ui
    assert "no (.+) ROM among (\\d+) file\\(s\\)" in ui
    assert "f\"seeders: {release.seeders}\"" in selection
    assert "no dump matched your preferred regions, so the set keeps " in collections
    assert "slug must be lower-case words joined by hyphens" in catalogue
    assert "declare at least one capability" in catalogue
    assert "ui.repository-host-is-not-an-allowed-so.5a31078d00" in ui
    assert "sniffedMessageTemplate" in ui
    assert "manualDiagnosticTitle(x.hollow)" in ui
    assert "manualDiagnosticTitle(x.header_detail||'')" in ui
    assert '"Nintendo logo at 0x104, CGB flag set"' in sniff
    assert '"Wii disc magic at 0x18"' in sniff
    assert 'f"release profile prefers {term!r}"' in profiles
    assert 'f"excluded by release profile ({term!r})"' in profiles
    assert 'f"missing a required term ({term!r})"' in profiles
    assert 'f"unknown platform: {platform_name!r}"' in app
    assert 'f"no {platform.name} ROM found; candidate count: {len(candidates)}."' in library
    assert 'f"two files in this download are both called {name!r}' in library


def test_manual_import_localizes_header_label_but_preserves_dat_value():
    source = (Path(__file__).parents[1] / "romarr" / "ui.py").read_text(
        encoding="utf-8"
    )
    from romarr.ui import UI_SOURCE_TO_ID
    assert f"interfaceMarkup('{UI_SOURCE_TO_ID['Header says']}')" in source
    assert """lang="und" dir="auto">'+esc(x.header_says)""" in source
    assert """+'header says '+esc(x.header_says)""" not in source


def test_runtime_status_fallbacks_and_generated_hub_errors_have_catalog_coverage():
    from romarr.ui import UI_LABELS

    source = (Path(__file__).parents[1] / "romarr" / "ui.py").read_text(
        encoding="utf-8"
    )
    runtime_labels = {
        "Bad",
        "Streamed",
        "Ready — you both have the same dump",
        "Playable, with a caveat",
        "Same game, different dumps",
        "They do not have this dump",
        "ROMarr has not hashed your copy yet",
    }
    assert "bad:'Bad'" in source
    netplay = re.search(r"const head=\{(.*?)\}\[r\.status\]", source, re.S)
    assert netplay
    netplay_labels = set(re.findall(r":'([^']+)'", netplay.group(1)))
    assert runtime_labels - {"Bad", "Streamed"} <= netplay_labels
    assert netplay_labels <= UI_LABELS.keys()
    route_labels = set(re.findall(r"routeRow\('[^']+','([^']+)'", source))
    assert {"Browser emulator", "Streamed", "Download only"} <= route_labels
    assert route_labels <= UI_LABELS.keys()
    assert runtime_labels <= UI_LABELS.keys()

    download_states = re.search(
        r"const DOWNLOAD_STATE_LABELS=\{(.*?)\};", source, re.S
    )
    assert download_states
    assert set(re.findall(r":'([^']+)'", download_states.group(1))) <= UI_LABELS.keys()

    library_states = {"Unreachable", "Cannot read", "Path missing", "Connected"}
    assert all(f"'{label}'" in source for label in library_states)
    assert library_states <= UI_LABELS.keys()

    actions = {"install", "enable", "disable"}
    generated_errors = {
        f"Could not {action} {{slug}} (HTTP {{status}})."
        for action in actions
    } | {
        f"Could not {action} {{slug}}: {{error}}"
        for action in actions
    }
    assert "Could not ${action} {slug} (HTTP {status})." in source
    assert "Could not ${action} {slug}: {error}" in source
    assert generated_errors <= UI_LABELS.keys()


def test_static_select_labels_use_interface_catalog_markers():
    source = (Path(__file__).parents[1] / "romarr" / "ui.py").read_text(
        encoding="utf-8"
    )
    from romarr.ui import UI_SOURCE_TO_ID
    for label in (
        "unrated",
        "All platforms",
        "Torrent",
        "Usenet",
        "Library",
        "Wanted",
        "Blocklist",
        "platform (match on disk)",
        "Base games",
        "Updates",
        "All three",
    ):
        assert label in UI_SOURCE_TO_ID, f"select label is missing from the catalog: {label}"
    assert (
        "const marker=hasLabel(source)?` data-i18n-key=\"${esc(stableLocalizationKey(source)||source)}\"`:'';"
        in source
    )


def test_public_auth_and_invitation_messages_have_catalog_coverage():
    from romarr.ui import UI_LABELS, link_page, login_page

    sources = {
        "This ROMarr already has a password. Sign in instead.",
        "Use at least {count} characters.",
        "two-factor code required or wrong",
        "Send the link however you like -- it carries no secret. Send the code separately if you can: by voice, by text, in another app. It works once, expires in 15 minutes, and you still confirm the peer here before they can see anything.",
        "This invitation carries no address for your server, so your friend's ROMarr cannot call you back. Set your public URL under Settings -> General, then mint a fresh invitation.",
        "the claim code is missing. It travels separately from the link on purpose -- ask your friend for the eight characters",
        "that claim code has expired -- ask your friend for a fresh one, it only lives 15 minutes",
        "Connected to {friend}. They confirm you on their side before you can see anything.",
        "Connected to {friend}: {count} title with hashes ROMarr can match on.",
        "Connected to {friend}: {count} titles with hashes ROMarr can match on.",
    }
    assert sources <= UI_LABELS.keys()

    setup = login_page(claimed=False)
    assert "Use at least {count} characters." in setup
    assert "window.ROMarrI18n.has(detail)" in setup
    invitation = link_page()
    assert "Checking this invitation…" in invitation
    assert "window.ROMarrI18n.translate(msg)" in invitation


def test_standalone_steam_result_uses_public_localization_and_escapes_message():
    from romarr.ui import UI_SOURCE_TO_ID

    page_html = steam_result_page("connected", "<img src=x onerror=alert(1)>")
    assert f'data-i18n-key="{UI_SOURCE_TO_ID["Steam connected"]}"' in page_html
    assert f'data-i18n-key="{UI_SOURCE_TO_ID["Back to Lists"]}"' in page_html
    assert "romarrng.interface-language" in page_html
    assert 'lang="und" dir="auto">&lt;img src=x onerror=alert(1)&gt;' in page_html
    assert "<img src=x onerror=alert(1)>" not in page_html


def test_interface_language_choice_survives_storage_failure_for_current_tab():
    import shutil
    import subprocess
    import pytest

    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js is required to exercise browser language preferences")

    scripts = _inline_scripts(page())
    script = next(x for x in scripts if "const INTERFACE_LANGUAGE_KEY" in x)
    language_helpers = script[
        script.index("const $=s=>document.querySelector(s);") : script.index("const j=")
    ]
    change_handler = script[
        script.index("const languageSelect=$('#interface-language');") : script.index(
            "  bindTheme();"
        )
    ]
    harness = r"""
let changeLanguage, syncLanguage;
let storedLanguage = null;
// the server-catalog translator reloads on a change; it is tested separately
const loadI18n = () => {};
let storageWritable = false;
const selector = {
  value: "en",
  addEventListener: (_name, handler) => { changeLanguage = handler; }
};
globalThis.navigator = {languages: ["en"], language: "en"};
const UI_CATALOG = JSON.parse(require("node:fs").readFileSync("romarr/ui-labels.json", "utf8"));
require("./romarr/i18n_runtime.js");
const UI_MESSAGES = UI_CATALOG.messages;
const UI_LABELS = Object.create(null);
const UI_SOURCE_TO_KEY = Object.create(null);
globalThis.localStorage = {
  getItem: () => storedLanguage,
  setItem: (_key, value) => {
    if (!storageWritable) throw new Error("storage unavailable");
    storedLanguage = String(value);
  }
};
globalThis.window = {
  addEventListener: (_name, handler) => { syncLanguage = handler; }
};
globalThis.Node = {ELEMENT_NODE: 1, TEXT_NODE: 3};
globalThis.NodeFilter = {SHOW_TEXT: 4};
globalThis.MutationObserver = class {
  observe() {}
};
const emptyElement = {
  nodeType: Node.ELEMENT_NODE,
  matches: () => false,
  closest: () => null,
  getAttribute: () => null,
  querySelectorAll: () => []
};
globalThis.document = {
  documentElement: {},
  nodeType: 9,
  body: emptyElement,
  querySelector: name => name === "#interface-language" ? selector : null,
  querySelectorAll: () => [],
  createTreeWalker: () => ({nextNode: () => false})
};
""" + language_helpers + change_handler + r"""
selector.value = "de";
changeLanguage();
applyInterfaceLanguage();
const storageFailureChoice = readInterfaceLanguage();
storageWritable = true;
selector.value = "es";
changeLanguage();
const successfulWriteChoice = readInterfaceLanguage();
storedLanguage = null;
syncLanguage({key: null, newValue: null});
const clearFallback = readInterfaceLanguage();
const selectedAfterClear = selector.value;
storedLanguage = "fr";
syncLanguage({key: INTERFACE_LANGUAGE_KEY, newValue: storedLanguage});
const crossTabLanguage = readInterfaceLanguage();
console.log(JSON.stringify({
  storageFailureChoice,
  successfulWriteChoice,
  crossTabLanguage,
  clearFallback,
  selectedAfterClear,
  selected: selector.value
}));
"""
    result = subprocess.run(
        [node, "-e", harness], text=True, capture_output=True, timeout=15
    )
    assert result.returncode == 0, result.stderr
    assert '"storageFailureChoice":"de"' in result.stdout
    assert '"successfulWriteChoice":"es"' in result.stdout
    assert '"crossTabLanguage":"fr"' in result.stdout
    assert '"clearFallback":"en"' in result.stdout
    assert '"selectedAfterClear":"system"' in result.stdout
    assert '"selected":"fr"' in result.stdout


def test_the_libraries_page_is_in_the_nav_and_rendered():
    """A feature configured only by hand-editing settings.json is not one most
    people can use."""
    html = page()
    assert 'data-page="libraries"' in html
    assert "RENDER.libraries" in html
    # The generic editor is driven by kind, so the library kind has to be known
    # to the schema cache or Add silently does nothing.
    assert "library: {}" in html
    assert "libraries:'Libraries'" in html


def test_the_status_page_names_each_library_rather_than_saying_romm():
    """With several libraries a hardcoded "RomM" row is both wrong and less
    informative than naming the servers actually configured."""
    html = page()
    assert "h.libraries||[]" in html


def test_a_list_field_round_trips_through_the_form():
    """Platform routing rules are a list. Without list handling the form would
    save the string "n64, snes" as a single platform name that matches nothing.
    """
    html = page()
    assert "if(f.type==='list')" in html
    assert "el.dataset.list ? el.value.split(',')" in html


def test_the_system_page_explains_and_builds_the_ggrequestz_webhook():
    html = page()
    assert "GG Requestz page" in html
    assert "row('GG Requestz page',g.ok,g.url" in html
    assert "Send approved GG Requestz requests to ROMarr." in html
    assert "REQUEST_WEBHOOK_URL=" in html
    assert "new URL('/api/v1/webhook/ggrequestz'" in html
    assert "target.searchParams.set('apikey',d.api_key)" in html
    assert "base.value=''" in html
    assert "base.oninput" in html
    assert "copy.disabled=true" in html
    assert "request.auto_approve" in html


def test_plugin_install_errors_are_displayed_in_the_hub():
    """A failed install used to refresh the catalogue and erase the API error."""
    html = page()
    assert "let q='', cap='', inst='', actionError=null" in html
    assert "if(!r.ok||result.ok!==true)" in html
    assert "actionError=result.error||result.reason" in html
    assert "esc(actionError)" in html


# -- the inline script must be parseable JavaScript (issue #48) ---------------
#
# The dashboard's whole interactivity is inline <script> blocks in the served
# page. One invalid line continuation -- a backslash right after a CLOSED
# string literal at end-of-line, which is legal Python but a JS SyntaxError --
# killed every click handler on the page while all server-side tests stayed
# green, because nothing ever parsed the emitted JavaScript. These tests parse
# it: a structural check that always runs, and a real `node --check` wherever
# node exists (CI and any dev machine; skipped rather than failed elsewhere).

def test_no_invalid_js_line_continuations_in_the_inline_scripts():
    """A `'` immediately followed by `\\` at end-of-line is a Python idiom
    that is NOT valid JavaScript: continuations only exist inside a string
    literal. JS allows a bare line break before `+`, so the backslash was
    never needed -- and it made the browser refuse the whole script."""
    offenders = []
    for n, script in enumerate(_inline_scripts(page())):
        for i, line in enumerate(script.splitlines(), 1):
            stripped = line.rstrip()
            if stripped.endswith("'\\") or stripped.endswith('"\\'):
                offenders.append(f"script {n} line {i}: {stripped[-40:]}")
    assert not offenders, "\n".join(offenders)


def test_the_inline_scripts_pass_node_syntax_check():
    import shutil
    import subprocess
    import tempfile

    node = shutil.which("node")
    if not node:
        import pytest
        pytest.skip("node is not installed; the structural test above covers it")
    for n, script in enumerate(_inline_scripts(page())):
        assert script.strip(), f"script block {n} is empty"
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False,
                                         encoding="utf-8", newline="\n") as f:
            f.write(script)
            path = f.name
        result = subprocess.run([node, "--check", path],
                                capture_output=True, text=True, timeout=60)
        assert result.returncode == 0, \
            f"script block {n} fails to parse:\n{result.stderr[:1500]}"


def test_searchable_platform_dropdowns_and_all_platforms_filter():
    """Issue #121: Searchable alphabetical platform dropdowns and consistent filter label."""
    html = page()
    # Searchable selector CSS and JS components are present
    assert ".rp-selector" in html
    assert ".rp-input" in html
    assert ".rp-dropdown" in html
    assert "enhancePlatformSelect" in html
    assert "platformsAZ" in html
    # Interactive Search uses consistent 'All platforms' label
    assert '<select id="s-plat"><option value="">All platforms</option>' in html
    # Fix Existing Filenames includes its display-only placeholder
    assert '<select id="rn-plat" aria-label="Rename platform"><option value="" disabled selected hidden>Select a Platform</option>' in html


def test_issue_122_platform_placeholder_defaults_and_dropdown_display():
    """Issue #122: Platform placeholder defaults, validation, and dropdown filtering."""
    html = page()
    # 1. Placeholders are present on Add New, Library Audit, and Fix Existing Filenames
    assert '<select id="g-plat"><option value="" disabled selected hidden>Select a platform</option>' in html
    assert '<select id="au-plat" aria-label="Audit platform" disabled><option value="" disabled selected hidden>Loading platforms…</option>' in html
    assert '<select id="rn-plat" aria-label="Rename platform"><option value="" disabled selected hidden>Select a Platform</option>' in html

    # 2. Handlers validate platform selection
    assert "if(!platform||auditButton.disabled)return;" in html
    assert "const platform=auditPlatform.value;" in html

    # 3. enhancePlatformSelect excludes disabled empty-value placeholders from dropdown list & search
    assert "if(o.disabled && o.value==='') continue;" in html


def test_sidebar_links_to_the_fork_and_its_downloads():
    html = page()
    assert html.index('id="github-star-link"') < html.index('id="fork-links"')
    assert 'href="https://github.com/snapetech-org/ROMarrNG/releases"' in html
    assert 'Android Beta' not in html
    assert 'href="#reports"' in html


def test_only_v118_builds_render_the_release_dialog(monkeypatch):
    from romarr import version

    monkeypatch.setattr(version, "VERSION", "1.17.0")
    assert '<dialog id="release-announcement"' not in page()
    monkeypatch.setattr(version, "VERSION", "1.18.0+fixture")
    assert '<dialog id="release-announcement"' in page()
    assert 'data-version="1.18.0"' in page()
