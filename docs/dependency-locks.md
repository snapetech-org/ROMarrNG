# Dependency locks and tested images

`requirements.in` selects runtime dependencies, including the pinned Playwright
client, and the immutable ROM Hub source archive. `requirements.lock` is the
complete runtime closure with artifact hashes; `requirements.txt` is its
identical scanner-compatible mirror. Test and build environments have separate
`.in`/`.lock` files. The
`requirements-runtime-base.in`/`.lock` pair pins pip and setuptools in the build
stage so patched tooling replaces outdated copies shipped by the Python base
image while dependencies are installed. Runtime pip is removed from the final
image. Native source installs require Python 3.12+ for the included ROM Hub
version. The Proxmox LXC updater retains a Python 3.11 compatibility path that
omits ROM Hub.

Regenerate the runtime, test, browser, Windows, fuzzer, CI, connector, Apple,
and Alpine locks with the repository's pinned `uv` container. Review every
changed package version and artifact hash:

```bash
scripts/lock-requirements.sh
```

The build and runtime-base locks remain separate pip-tools inputs:

```bash
pip-compile --generate-hashes --resolver=backtracking --output-file=requirements-build.lock requirements-build.in
pip-compile --allow-unsafe --generate-hashes --resolver=backtracking --output-file=requirements-runtime-base.lock requirements-runtime-base.in
```

Install the build lock first, then the intended environment with
`--no-build-isolation --require-hashes`. This prevents an sdist build from
silently fetching unpinned build dependencies. The build stage installs
`requirements-runtime-base.lock` after copying application packages, replacing
the vulnerable pip and setuptools copies that ship in the pinned base image.
The final runtime keeps the patched setuptools but removes pip and ensurepip
because they are not required to run ROMarrNG.
Verify both supported native architectures and the production Python version
after updating locks.

The Dockerfile pins the Python builder manifest and Debian runtime manifest
digests. `docker/debian-builder.sources` selects signed Trixie indexes matching
the Python builder; `docker/debian.sources` selects signed Forky runtime indexes
at the same fixed snapshot timestamp. Update each base and its matching
timestamp deliberately, then rebuild and scan. Snapshot signature verification
remains enabled; only index expiry checking is disabled for the historical
snapshot. Playwright is pinned in the runtime lock, and the image installs its
matching Chromium build and system dependencies during the image build.

Image validation exports the image it exercised as an artifact. Release
publication loads that artifact and publishes the same platform image, then
assembles the multi-architecture manifest from pushed digests; it does not
rebuild after testing. Publication is a separate explicit release operation.
These controls identify dependency inputs and preserve tested images; they do
not claim bit-for-bit reproducibility across different build engines.
