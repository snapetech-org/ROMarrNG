#!/bin/sh
# Regenerate the hash-pinned runtime, test, browser, fuzz, CI, and Apple locks with uv in a container.
# pinned by digest so the result does not depend on what is installed locally.
# Needs Docker. Review the diff: every package and every file hash is listed.
set -eu
cd "$(dirname "$0")/.."
UV=ghcr.io/astral-sh/uv:python3.13-bookworm-slim@sha256:531f855bda2c73cd6ef67d56b733b357cea384185b3022bd09f05e002cd144ca
docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.15 \
  requirements.in -o requirements.lock
cp requirements.lock requirements.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.13 \
  requirements-test.in -o requirements-test.lock

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.14 \
  --no-emit-package rom-hub locks/browser-runtime.in -o locks/browser-runtime.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --python-version 3.14 \
  --python-platform x86_64-pc-windows-msvc locks/windows-runtime.in -o locks/windows-runtime.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.14 \
  fuzz/requirements.in -o fuzz/requirements.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.13 \
  locks/ci.in -o locks/ci.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.13 \
  locks/connectors-ci.in -o locks/connectors-ci.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.13 \
  locks/apple-runtime.in -o locks/apple-runtime.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.15 \
  --no-emit-package rom-hub --no-emit-package playwright --no-emit-package greenlet locks/alpine-runtime.in -o locks/alpine-runtime.txt

docker run --rm -v "$PWD:/work" -w /work "$UV" \
  uv pip compile --generate-hashes --universal --python-version 3.15 \
  --no-emit-package rom-hub --no-emit-package playwright --no-emit-package greenlet locks/alpine-discord.in -o locks/alpine-discord.txt
