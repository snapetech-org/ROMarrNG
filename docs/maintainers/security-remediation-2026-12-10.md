# Security remediation review — 2026-12-10

## Scope

This review covered the Python dependency locks, Debian runtime packages,
container base, archive parsing boundary, and the repository's local and CI
security scanner versions. It complements Dependabot; a clean dependency alert
list does not cover operating system packages, base images, parser input
boundaries, or scanner freshness.

## Changes

- Updated the Python base image to the current Python 3.14 slim digest and
  refreshed the pinned Debian package snapshots to 2026-12-10. The build stage
  stays on Trixie to match the Python base; the runtime now uses the pinned,
  multi-architecture Debian Forky slim image and Forky snapshot.
- Updated Authlib to 1.9.11 across all runtime and test locks. This release
  includes OAuth/OIDC state handling and JWT/JWS robustness fixes. Updated
  Playwright to 1.65.3 and pip to 26.3.1 in its build/runtime tooling locks.
- Added `libatomic1`, required by the refreshed Playwright Node driver at
  container startup.
- Removed pip and ensurepip from the runtime image. Hash-locked dependency
  installation remains in the builder, while runtime plugin installation keeps
  its required Git client.
- Updated the Semgrep and Trivy versions used by local and CI scans.
- Added a format-signature check before ROMarr sends `.7z` or `.rar` files to
  libarchive. ROMarr's supported 7z and RAR signatures remain accepted; files
  with other formats under those suffixes are rejected before archive parsing.

## Findings and residual risk

The published `latest` image initially had 165 HIGH/CRITICAL findings (one
CRITICAL, 164 HIGH); the updated Trixie-based candidate had 99 (one CRITICAL,
98 HIGH). The final Forky runtime candidate scans at **zero CRITICAL and zero
HIGH CVEs**. That includes removal of the `libxml2` CVE and the other Debian
package findings. Removing runtime pip also removed the scanner's setuptools
finding, which came from pip's embedded build-environment SBOM rather than the
installed setuptools 84.2.1 package.

The local image was built for `linux/amd64` from Debian Forky snapshot
`20261210T130000Z` and scanned with Trivy 0.77.0's current vulnerability
database on 2026-12-10. Its image ID is
`sha256:136dd42816eb2418cf0df32272a149fecf0dc764d646ac2383c1036aa817faf0`.
Git and the headless Chromium runtime remain because ROM Hub plugin
installation and browser-based acquisition depend on them. Current-head CI
then rebuilt and booted the native AMD64 and ARM64 images successfully, and
passed the native test, acquisition, Windows, Trivy, Semgrep, and release-note
gates in [workflow run 48579389158](https://github.com/snapetech-org/ROMarrNG/actions/runs/48579389158).

## Validation

- Built the amd64 candidate image successfully.
- Final local image scan: 0 CRITICAL/HIGH CVEs (Trivy 0.77.0).
- Container imports `romarr.app`, reports healthy under its normal entrypoint,
  and confirms the runtime `pip` command is absent. Direct local browser launch
  is blocked by this nested Docker host's sandbox restriction; packaged
  acquisition passed on both native CI architectures.
- The local focused pytest run cannot collect this checkout's tests because
  the host Python environment lacks the project dependency `authlib`; the full
  pytest suites passed on native AMD64 and ARM64 CI.

The filesystem scan previously reported no Python dependency CVEs and the
documented Docker root-user misconfiguration exception (DS-0002); this is not
a CVE. The v0.14.24 release is being prepared from the validated main head.
