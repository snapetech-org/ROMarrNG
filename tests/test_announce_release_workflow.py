from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_announce_recovery_only_posts_an_existing_release_from_main():
    workflow = (ROOT / ".github" / "workflows" / "announce-release.yml").read_text(
        encoding="utf-8"
    )

    assert "workflow_dispatch:" in workflow
    assert "if: github.ref == 'refs/heads/main'" in workflow
    assert "contents: read" in workflow
    assert "actions: read" in workflow
    assert "packages: write" not in workflow
    assert "git merge-base --is-ancestor" in workflow
    assert 'gh release view "$RELEASE_TAG"' in workflow
    assert "isDraft == false" in workflow
    assert "python scripts/announce_release.py" in workflow
    assert "secrets.DISCORD_RELEASE_WEBHOOK" in workflow
    assert "secrets.DISCORD_ROMARRNG_WEBHOOK" in workflow
    assert "inputs.receipt_run_id" in workflow
    assert "discord-release-receipts-" in workflow


def test_docker_release_requires_the_tag_to_be_on_main():
    workflow = (ROOT / ".github" / "workflows" / "docker.yml").read_text(
        encoding="utf-8"
    )
    assert "inputs.release_tag" in workflow
    assert '"$ACTION" != "publish"' in workflow
    assert "git merge-base --is-ancestor" in workflow


def test_published_release_builds_images_and_stable_aliases():
    workflow = (ROOT / ".github" / "workflows" / "docker.yml").read_text(
        encoding="utf-8"
    )

    assert "release:\n    types: [published]" in workflow
    assert "github.event.release.tag_name" in workflow
    assert "scripts/release/release_cli.py resolve --tag \"$TAG\"" in workflow
    assert "type=raw,value=latest" in workflow
    assert "github.event_name == 'release' && !contains(github.event.release.tag_name, '-')" in workflow
    assert "(inputs.release_tag != '' || github.event_name == 'release') && 'stable-releases'" in workflow


def test_image_jobs_use_the_tested_commit_and_ci_cannot_publish():
    import yaml

    jobs = yaml.safe_load((ROOT / ".github/workflows/docker.yml").read_text())["jobs"]
    assert jobs["native-arm64"]["needs"] == "test"
    for name in ("native-arm64", "image", "image-browser"):
        job = jobs[name]
        assert job["steps"][0]["with"]["ref"] == "${{ needs.test.outputs.revision }}"
        if name == "native-arm64":
            continue
        assert job["concurrency"]["queue"] == "max"
        assert job["concurrency"]["cancel-in-progress"] is False
        push = next(step for step in job["steps"] if step.get("id") == "push")
        assert "inputs.action == 'publish'" in push["if"]
        assert "needs.test.outputs.revision" in push["with"]["build-args"]
        tags = next(step for step in job["steps"] if step.get("id") == "meta")["with"]["tags"]
        assert "needs.test.outputs.version" in tags
        nightly = next(line for line in tags.splitlines() if "value=nightly" in line)
        assert "github.event_name == 'push'" in nightly
        assert "github.ref == 'refs/heads/main'" in nightly


def test_publisher_rechecks_stable_tag_on_a_local_remote(tmp_path):
    import os
    import shutil
    import subprocess
    import sys

    import pytest
    import yaml

    if sys.platform != "linux" or not shutil.which("bash") or not shutil.which("git"):
        pytest.skip("requires Linux release tools")
    jobs = yaml.safe_load((ROOT / ".github/workflows/docker.yml").read_text())["jobs"]
    scripts = []
    for name in ("image", "image-browser"):
        steps = jobs[name]["steps"]
        push_index = next(i for i, step in enumerate(steps) if step.get("id") == "push")
        guard = steps[push_index - 1]
        assert guard["if"] == "needs.test.outputs.tag != ''"
        scripts.append(guard["run"])
    assert scripts[0] == scripts[1]

    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["GIT_ALLOW_PROTOCOL"] = "file"
    origin, work = tmp_path / "origin", tmp_path / "work"

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=test@localhost", *args],
            cwd=origin, env=env, text=True, timeout=10,
        ).strip()

    origin.mkdir()
    git("init", "-q", "-b", "main")
    git("commit", "-q", "--allow-empty", "-m", "release")
    git("tag", "-a", "v1.9.0", "-m", "stable")
    git("tag", "v2.0.0-rc.1")
    revision = git("rev-parse", "HEAD")
    git("clone", "-q", str(origin), str(work))

    def permits(tag, sha=revision):
        return subprocess.run(
            ["bash", "-c", scripts[0]], cwd=work, timeout=15,
            env={**env, "TAG": tag, "REVISION": sha}, capture_output=True,
        ).returncode == 0

    assert permits("v1.9.0")
    assert not permits("v1.9.0", "0" * 40)
    git("commit", "-q", "--allow-empty", "-m", "newer release")
    git("tag", "v1.10.0")
    assert not permits("v1.9.0")
    assert permits("v2.0.0-rc.1")
    git("tag", "-d", "v2.0.0-rc.1")
    assert not permits("v2.0.0-rc.1")
