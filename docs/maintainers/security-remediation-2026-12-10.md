# Security remediation review — 2026-12-10

## Scope

This review covered the Python dependency locks, Debian runtime packages,
container base, archive parsing boundary, and the repository's local and CI
security scanner versions. It complements Dependabot; a clean dependency alert
list does not cover operating system packages, base images, parser input
boundaries, or scanner freshness.

## Changes

- Updated the Python base image to the current Python 3.14 slim digest and
  refreshed the pinned Debian Trixie package snapshot to 2026-12-10.
- Updated Authlib to 1.9.11 across all runtime and test locks. This release
  includes OAuth/OIDC state handling and JWT/JWS robustness fixes. Updated
  Playwright to 1.65.3 and pip to 26.3.1 in its build/runtime tooling locks.
- Added `libatomic1`, required by the refreshed Playwright Node driver at
  container startup.
- Updated the Semgrep and Trivy versions used by local and CI scans.
- Added a format-signature check before ROMarr sends `.7z` or `.rar` files to
  libarchive. ROMarr's supported 7z and RAR signatures remain accepted; files
  with other formats under those suffixes are rejected before archive parsing.

## Findings and residual risk

The published `latest` image scan began with 165 HIGH/CRITICAL package
findings (one CRITICAL, 164 HIGH) on each checked architecture. The rebuilt
amd64 candidate has 99 findings (one CRITICAL, 98 HIGH). The Debian OS package
findings with fixes available in the selected snapshot were eliminated. Most
remaining package findings do not yet have a Debian Trixie fixed version; the
scanner also flags a setuptools version embedded in pip's wheel metadata,
which is a known false positive documented in the security scanning guide.

The remaining CRITICAL scanner result is CVE-2026-6653 in Debian's `libxml2`
2.12.7 package, pulled in by `libarchive-tools`. Debian's tracker currently
lists Trixie as vulnerable without a fix, while classifying the issue as
minor/no-DSA. ROMarr now rejects non-7z and non-RAR signatures before invoking
libarchive, reducing exposure through ROM archive imports. The OS package
finding remains open and must be rescanned when Debian publishes a Trixie fix.

## Validation

- Built the amd64 candidate image successfully.
- Semgrep 1.188.0: 0 findings across 305 tracked files.
- Trivy 0.77.0 filesystem scan: 0 Python dependency vulnerabilities, 0
  detected secrets, and the existing acknowledged Docker root-user finding
  (DS-0002).
- Trivy 0.77.0 image scan: 99 HIGH/CRITICAL findings, including the single
  unpatched `libxml2` CVE described above.

No release or deployment was performed. Re-run image scanning after updating
the Debian snapshot, especially once CVE-2026-6653 is fixed for Trixie.
