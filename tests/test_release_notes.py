from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import release_notes


def git(repository: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", *arguments],
        cwd=repository,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    )
    return result.stdout.strip()


def test_release_tag_check_ignores_future_tags(tmp_path):
    repository = tmp_path / "repository"
    scripts = repository / "scripts"
    scripts.mkdir(parents=True)
    shutil.copy2(ROOT / "scripts" / "release_notes.py", scripts / "release_notes.py")
    (repository / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [0.14.7] - 2026-10-12\n\nOlder release.\n",
        encoding="utf-8",
    )

    git(repository, "init", "--quiet")
    git(repository, "config", "user.name", "Release Check Test")
    git(repository, "config", "user.email", "release-check@example.invalid")
    git(repository, "add", "scripts/release_notes.py", "CHANGELOG.md")
    git(repository, "commit", "--quiet", "-m", "release v0.14.7")
    git(repository, "tag", "v0.14.7")
    release_head = git(repository, "rev-parse", "HEAD")

    with (repository / "CHANGELOG.md").open("a", encoding="utf-8") as changelog:
        changelog.write("\n## [0.14.8] - 2026-10-13\n\nNewer release.\n")
    git(repository, "add", "CHANGELOG.md")
    git(repository, "commit", "--quiet", "-m", "release v0.14.8")
    git(repository, "tag", "v0.14.8")
    git(repository, "checkout", "--quiet", "--detach", release_head)

    result = subprocess.run(
        [sys.executable, str(scripts / "release_notes.py"), "check-changelog-tags"],
        cwd=repository,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    assert result.returncode == 0, result.stderr
    assert "covers all 1 ROMarrNG published release tag(s)" in result.stdout


def test_release_tag_check_ignores_tags_from_merged_upstream_history(tmp_path):
    repository = tmp_path / "repository"
    scripts = repository / "scripts"
    scripts.mkdir(parents=True)
    shutil.copy2(ROOT / "scripts" / "release_notes.py", scripts / "release_notes.py")
    (repository / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")

    git(repository, "init", "--quiet")
    git(repository, "config", "user.name", "Release Check Test")
    git(repository, "config", "user.email", "release-check@example.invalid")
    git(repository, "add", "scripts/release_notes.py", "CHANGELOG.md")
    git(repository, "commit", "--quiet", "-m", "repository base")
    git(repository, "branch", "-M", "main")
    (repository / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [0.14.7] - 2026-10-12\n\nOlder release.\n",
        encoding="utf-8",
    )
    git(repository, "add", "CHANGELOG.md")
    git(repository, "commit", "--quiet", "-m", "release v0.14.7")
    git(repository, "tag", "v0.14.7")
    git(repository, "checkout", "--quiet", "-b", "upstream-main", "main~1")
    (repository / "upstream.txt").write_text("upstream history\n", encoding="utf-8")
    git(repository, "add", "upstream.txt")
    git(repository, "commit", "--quiet", "-m", "upstream release")
    git(repository, "tag", "v1.0.0")
    upstream_head = git(repository, "rev-parse", "HEAD")
    git(repository, "update-ref", "refs/remotes/upstream/main", upstream_head)
    git(repository, "checkout", "--quiet", "main")
    git(repository, "merge", "--quiet", "--no-ff", "-m", "merge upstream", "upstream-main")

    with (repository / "CHANGELOG.md").open("a", encoding="utf-8") as changelog:
        changelog.write("\n## [0.14.8] - 2026-10-13\n\nNewer release.\n")
    git(repository, "add", "CHANGELOG.md")
    git(repository, "commit", "--quiet", "-m", "release v0.14.8")
    git(repository, "tag", "v0.14.8")

    result = subprocess.run(
        [sys.executable, str(scripts / "release_notes.py"), "check-changelog-tags"],
        cwd=repository,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    assert result.returncode == 0, result.stderr
    assert "covers all 2 ROMarrNG published release tag(s)" in result.stdout


def test_assemble_uses_prepared_notes_when_fragments_are_already_tagged(
    tmp_path, monkeypatch, capsys
):
    changelog = tmp_path / "release-notes.md"
    output = tmp_path / "assembled.md"
    prepared = (
        "## [0.14.26] - 2026-12-14\n\n"
        "### User-facing changes\n\n"
        "#### Fixed\n\n"
        "- **Downloads:** Completed downloads can now import when names differ.\n"
    )
    changelog.write_text(prepared, encoding="utf-8")
    monkeypatch.setattr(release_notes, "notes_for_range", lambda *_: ([], []))
    arguments = type("Arguments", (), {
        "previous_tag": "v0.14.25",
        "head": "HEAD",
        "changelog": str(changelog),
        "output": str(output),
        "require_prepared_changelog": True,
        "allow_existing_prepared_changelog": True,
    })()

    assert release_notes.command_assemble(arguments) == 0
    assert output.read_text(encoding="utf-8") == prepared
    assert "already present in the previous tag" in capsys.readouterr().out


def test_assemble_does_not_accept_an_empty_prepared_changelog(
    tmp_path, monkeypatch, capsys
):
    changelog = tmp_path / "release-notes.md"
    output = tmp_path / "assembled.md"
    changelog.write_text(
        "## [0.14.26] - 2026-12-14\n\n### User-facing changes\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(release_notes, "notes_for_range", lambda *_: ([], []))
    arguments = type("Arguments", (), {
        "previous_tag": "v0.14.25",
        "head": "HEAD",
        "changelog": str(changelog),
        "output": str(output),
        "require_prepared_changelog": True,
        "allow_existing_prepared_changelog": True,
    })()

    assert release_notes.command_assemble(arguments) == 1
    assert not output.exists()
    assert "contain no entries" in capsys.readouterr().err
