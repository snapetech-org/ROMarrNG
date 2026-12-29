"""ROM Hub results keep the platform their plugin reported (#740)."""
from romarr import hub
from romarr.app import ROMarr
from romarr.platforms import resolve
from romarr.selection import Release, infer_platform, judge


def _hub_rows(svc, monkeypatch, rows):
    """Run rows through _hub_releases with the Hub stubbed out."""
    monkeypatch.setattr(hub, "available", lambda: True)
    monkeypatch.setattr(svc, "_hub_enabled", lambda: True)
    monkeypatch.setattr(hub, "search", lambda *a, **k: (rows, ""))
    monkeypatch.setattr(hub, "resolve_torrents", lambda r: r, raising=False)
    return svc._hub_releases("Mario Party 6", None)


def test_an_unrestricted_search_keeps_the_plugin_platform(tmp_path, monkeypatch):
    """With "All platforms" selected the plugin's own platform must survive,
    so the result shows the same badge as a GameCube-only search."""
    svc = ROMarr({"ROMARR_DATA": str(tmp_path / "s.json")})
    rows = [
        {"title": "Mario Party 6", "plugin": "vimm", "source_id": "v1", "platform": "ngc"},
        {"title": "Mario Party 6 (magnet)", "plugin": "torrents", "source_id": "t1",
         "platform": "ngc", "magnet": "magnet:?xt=urn:btih:" + "a" * 40},
    ]
    got = _hub_rows(svc, monkeypatch, rows)
    assert [r.platform_hint for r in got] == ["ngc", "ngc"]
    assert [infer_platform(r).slug for r in got] == ["ngc", "ngc"]


def test_an_alias_is_normalised_and_an_unknown_code_is_not_invented(tmp_path, monkeypatch):
    """A plugin alias resolves to ROMarr's slug; an unknown code stays empty
    so inference falls back to the title rather than trusting garbage."""
    svc = ROMarr({"ROMARR_DATA": str(tmp_path / "s.json")})
    rows = [
        {"title": "Mario Party 6", "plugin": "vimm", "source_id": "v1", "platform": "gamecube"},
        {"title": "Mario Party 6", "plugin": "vimm", "source_id": "v2", "platform": "not-a-console"},
        {"title": "Mario Party 6", "plugin": "vimm", "source_id": "v3"},
    ]
    got = _hub_rows(svc, monkeypatch, rows)
    assert [r.platform_hint for r in got] == ["ngc", "", ""]


def test_hub_platform_declaration_uses_the_fork_release_hint():
    """Upstream's scorer name resolves to the ROMarrNG source hint."""
    release = Release(
        title="Mario Party 6", size=0, seeders=0, categories=(1000,),
        download_url="https://example.invalid/game", protocol="hub",
        platform_hint="ngc",
    )

    assert release.platform_slug == "ngc"
    assert judge(release, "Mario Party 6", resolve("ngc")).points > 0
    assert judge(release, "Mario Party 6", resolve("snes")).points < 0
