"""Keep in-app community links scoped to the independently maintained fork."""

from __future__ import annotations

import pathlib

from romarr import notify, ui
from romarr.openapi import DESCRIPTIONS


ROOT = pathlib.Path(__file__).resolve().parents[1]
ISSUES_URL = "https://github.com/snapetech-org/ROMarrNG/issues"
PROJECT_URL = "https://github.com/snapetech-org/ROMarrNG"
DISCORD_URL = "https://discord.gg/ZVzTpDjNV7"


def test_in_app_ui_links_to_fork_support_without_upstream_fundraising():
    html = ui.page()
    assert ISSUES_URL in html
    assert PROJECT_URL in html
    assert 'id="issues-link"' in html
    assert 'id="project-link"' in html
    assert "romarr.app/opc" not in html
    assert "open_collective" not in html
    assert "/api/v1/webhook/opencollective" not in html


def test_no_upstream_fundraising_webhook_or_account_is_claimed():
    assert "opencollective" not in notify.EVENTS
    assert "/api/v1/webhook/opencollective" not in DESCRIPTIONS
    assert not (ROOT / "website" / "opc").exists()
    assert not (ROOT / ".github" / "FUNDING.yml").exists()

    for rel in (
        "README.md",
        "docs/OFFICIAL-DISTRIBUTION.md",
        "docs/FEATURES.md",
        "website/index.html",
    ):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "/opc" not in text, f"/opc leaked into {rel}"
        assert "/api/v1/webhook/opencollective" not in text

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert ISSUES_URL in readme
    assert PROJECT_URL in readme
    assert DISCORD_URL in readme
    assert "https://github.com/snapetech-org/ROMarrNG/discussions" in readme
