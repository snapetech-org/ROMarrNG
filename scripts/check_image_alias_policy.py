#!/usr/bin/env python3
"""Guard the canonical GHCR namespace and stable alias publishing policy."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
LEGACY_IMAGE = "ghcr.io/snapetech/romarrng"
CANONICAL_IMAGE = "ghcr.io/snapetech-org/romarrng"
INSTALL_SURFACES = (
    "README.md",
    "docker-compose.yml",
    "SECURITY.md",
    "docs/INSTALL.md",
    "docs/PROOF.md",
    "homeassistant/romarr/config.yaml",
    "packaging/unraid/romarrng.xml",
    "romarr/browser.py",
    "romarr/ecosystem.py",
    "tests/test_fork_image.py",
    "tests/test_browser_musl.py",
    "tests/test_brand.py",
)
STANDARD_ALIASES = ("latest", "main", "master", "stable")


def main() -> int:
    problems: list[str] = []
    workflow_path = ROOT / ".github/workflows/docker.yml"
    workflow = workflow_path.read_text()

    if "inputs.release_tag != ''" not in workflow:
        problems.append("Docker workflow must require an explicit release tag")
    for alias in STANDARD_ALIASES:
        expected = (
            "type=raw,value="
            + alias
            + ",enable=${{ (github.event_name == 'workflow_dispatch' && inputs.release_tag != '' && !contains(inputs.release_tag, '-')) || (github.event_name == 'release' && !contains(github.event.release.tag_name, '-')) }}"
        )
        configured = [
            line.strip()
            for line in workflow.splitlines()
            if line.strip().startswith(f"type=raw,value={alias},")
        ]
        if configured != [expected]:
            problems.append(f"Docker workflow must set {alias} only on version-tag builds")
    for obsolete in ("DOCKERHUB_", "docker.io/snapetech/romarrng"):
        if obsolete in workflow:
            problems.append(f"Docker workflow still contains obsolete publisher reference: {obsolete}")
    if "name=ghcr.io/${GITHUB_REPOSITORY,,}" not in workflow:
        problems.append("Docker workflow must publish to the current repository's GHCR package")
    # Validation can overlap. The two distinct publishing lanes each
    # serialize all release tags, and both must recheck ownership before push.
    for job in ("image", "image-browser"):
        block = workflow.split(f"\n  {job}:\n", 1)[-1].split("\n  image-browser:\n", 1)[0]
        expected_group = "group: docker-publish-" + job + "-${{ (inputs.release_tag != '' || github.event_name == 'release') && 'stable-releases' || github.ref }}"
        if not all(token in block for token in (expected_group, "queue: max", "cancel-in-progress: false",
                                               "ref: ${{ needs.test.outputs.revision }}",
                                               "git merge-base --is-ancestor", "git tag --merged")):
            problems.append(f"{job} must serialize releases and verify the tested revision")
        if not 0 <= block.find("git tag --merged") < block.find("id: push"):
            problems.append(f"{job} must reject stale aliases before pushing")
    for alias in ("browser", "stable-browser"):
        expected = "type=raw,value=" + alias + ",enable=${{ needs.test.outputs.tag != '' && !contains(needs.test.outputs.tag, '-') }}"
        if [line.strip() for line in workflow.splitlines() if line.strip().startswith(f"type=raw,value={alias},")] != [expected]:
            problems.append(f"{alias} must follow tested stable releases")
    if "python scripts/check_stable_image_tags.py" not in workflow:
        problems.append("Docker workflow must verify published aliases against the stable release")

    for name in INSTALL_SURFACES:
        path = ROOT / name
        content = path.read_text()
        if LEGACY_IMAGE in content:
            problems.append(f"{name} still refers to the retired GHCR namespace")
        if CANONICAL_IMAGE not in content:
            problems.append(f"{name} does not point to {CANONICAL_IMAGE}")

    if problems:
        print("Stable image alias policy failed:", file=sys.stderr)
        for problem in problems:
            print(f"- {problem}", file=sys.stderr)
        return 1

    print("Stable image alias policy is consistent with snapetech-org/romarrng.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
