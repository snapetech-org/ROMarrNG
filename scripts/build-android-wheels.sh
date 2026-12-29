#!/usr/bin/env bash
# Cross-compile the pinned native Python wheels used by the Android app.
# Uses the headers and shared libraries from the exact Chaquopy runtime.
#
#   scripts/build-android-wheels.sh [OUT_DIR]     (default desktop/android/wheels)
#   scripts/build-android-wheels.sh --prepare-targets CACHE_DIR
#   scripts/build-android-wheels.sh --target-cache-key
#   ROMARR_ANDROID_TARGET_CACHE reuses hash-verified target archives.
#
# Requires CPython 3.13, the Android NDK, rustup, make, curl and unzip.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# The app's minSdk (app/build.gradle), and the Python Chaquopy 17.2.0 embeds.
api=24
chaquopy_target=3.13.16-0
pydantic_core=2.50.5
pydantic_core_sha256=1e740886083ff95530d694e6a3f09ed914bcf92a496d16acd307c6c3484fc36d
cffi=2.1.1
cryptography=50.0.2
pycryptodomex=3.24.2
libffi=3.5.2
declare -A target_sha256=(
  [arm64-v8a]=fae8cfd4d3910b6f978b22279fe820c0c6ba49d0ea20f7b106aa6130f1c8f355
  [x86_64]=77a6a3325aff0a171c36c11c8c3b2204a53783a3d42c29cff10a5ddecee5bfb6
)
declare -A triple=([arm64-v8a]=aarch64-linux-android [x86_64]=x86_64-linux-android)
stage=""

if [[ "${1:-}" == --target-cache-key ]]; then
  printf '%s\n' "$chaquopy_target" "${target_sha256[arm64-v8a]}" "${target_sha256[x86_64]}" |
    sha256sum | cut -d ' ' -f 1
  exit
fi

fetch() {  # url sha256 dest [curl options...]
  local url="$1" checksum="$2" destination="$3"
  shift 3
  printf 'Downloading %s\n' "$url"
  curl --proto '=https' --proto-redir '=https' --fail --silent \
    --show-error --location --output "$destination" "$@" "$url" || return 1
  printf '%s  %s\n' "$checksum" "$destination" | sha256sum --check --quiet ||
    { printf 'Hash mismatch for %s.\n' "$url" >&2; return 1; }
}

prepare_target() {
  local abi="$1" directory="$2" archive target_path
  archive="$directory/target-$chaquopy_target-$abi.zip"
  if [[ -f "$archive" && ! -L "$archive" ]] &&
      printf '%s  %s\n' "${target_sha256[$abi]}" "$archive" | sha256sum --check --status; then
    printf 'Using verified Chaquopy target for %s\n' "$abi"
    return
  fi
  target_path="com/chaquo/python/target/$chaquopy_target/${archive##*/}"
  # Stage on the cache filesystem; publish only after digest verification.
  stage="$(mktemp -- "$directory/.target.XXXXXXXX")"
  # curl retries transient errors once and honors Maven Central Retry-After.
  fetch "https://repo.maven.apache.org/maven2/$target_path" \
    "${target_sha256[$abi]}" "$stage" \
    --retry 1 --retry-delay 60 --retry-max-time 180 --connect-timeout 20 --max-time 90
  mv -fT -- "$stage" "$archive"
  stage=""
}

if [[ "${1:-}" == --prepare-targets ]]; then
  target_directory="${2:?Set a directory for the verified Chaquopy archives}"
  mkdir -p -- "$target_directory"
  trap 'if [[ -n "$stage" ]]; then rm -f -- "$stage"; fi' EXIT
  prepare_target arm64-v8a "$target_directory"
  prepare_target x86_64 "$target_directory"
  exit
fi

out="$(mkdir -p "${1:-$root/desktop/android/wheels}" && cd "${1:-$root/desktop/android/wheels}" && pwd)"
python="${ROMARR_BUILD_PYTHON:-python3}"
"$python" -I -c 'import sys; assert sys.version_info[:2] == (3, 13), "Android wheels require Python 3.13"'
export MAKEFLAGS="${MAKEFLAGS:--j$(getconf _NPROCESSORS_ONLN)}"
ndk="${ANDROID_NDK_HOME:-${ANDROID_NDK_LATEST_HOME:-}}"
[ -n "$ndk" ] && [ -d "$ndk/toolchains/llvm/prebuilt" ] || {
  echo "Set ANDROID_NDK_HOME to an Android NDK (r26 or newer)." >&2; exit 1; }
host="$(ls "$ndk/toolchains/llvm/prebuilt" | head -n1)"
bin="$ndk/toolchains/llvm/prebuilt/$host/bin"
work="$(mktemp -d)"
trap 'rm -rf -- "$work"; if [[ -n "$stage" ]]; then rm -f -- "$stage"; fi' EXIT

target_directory="${ROMARR_ANDROID_TARGET_CACHE:-$work/targets}"
mkdir -p -- "$target_directory"

fetch "https://files.pythonhosted.org/packages/source/p/pydantic-core/pydantic_core-$pydantic_core.tar.gz" \
  "$pydantic_core_sha256" "$work/pydantic_core.tar.gz" --retry 4
fetch "https://files.pythonhosted.org/packages/source/c/cffi/cffi-$cffi.tar.gz" \
  dd31f52ea1086513bb9df30f8fcee9b8918323ae067a3d5b78bc826a000712be "$work/cffi.tar.gz"
fetch "https://files.pythonhosted.org/packages/source/c/cryptography/cryptography-$cryptography.tar.gz" \
  7b46165bb56eb4704e2eaaf86f3c940d19154535d9b0ca7d6d590b04060e00d5 "$work/cryptography.tar.gz"
fetch "https://files.pythonhosted.org/packages/source/p/pycryptodomex/pycryptodomex-$pycryptodomex.tar.gz" \
  e4dbc29e2575365d15e272f769329106277649aea081e2119cf43d66950f8f8f "$work/pycryptodomex.tar.gz"
fetch "https://github.com/libffi/libffi/releases/download/v$libffi/libffi-$libffi.tar.gz" \
  f3a3082a23b37c293a4fcd1053147b371f2ff91fa7ea1b2a52e335676bac82dc "$work/libffi.tar.gz"

"$python" -m venv "$work/build"
build_python="$work/build/bin/python"
"$build_python" -m pip install --only-binary :all: --require-hashes -r "$root/locks/android-wheel-build.txt"


for abi in arm64-v8a x86_64; do
  t="${triple[$abi]}"
  platform="android_${api}_${abi//-/_}"
  if [[ -f "$out/pydantic_core-$pydantic_core-cp313-cp313-$platform.whl" &&
        -f "$out/cffi-$cffi-cp313-cp313-$platform.whl" &&
        -f "$out/cryptography-$cryptography-cp313-cp313-$platform.whl" &&
        -f "$out/pycryptodomex-$pycryptodomex-cp313-abi3-$platform.whl" ]]; then
    echo "Native Python wheels for $abi are already built"
    continue
  fi
  prepare_target "$abi" "$target_directory"
  sdk="$work/sdk-$abi"
  unzip -q "$target_directory/target-$chaquopy_target-$abi.zip" \
    "include/*" "jniLibs/$abi/*" -d "$sdk"
  lib="$sdk/jniLibs/$abi"
  # Rust's openssl-sys looks for libssl.so and libcrypto.so. Their SONAMEs
  # still point to the original Chaquopy libraries in the packaged app.
  ln -s libcrypto_python.so "$lib/libcrypto.so"
  ln -s libssl_python.so "$lib/libssl.so"
  workspace="$work/src-$abi"
  mkdir -p "$workspace"
  for package in cffi cryptography libffi pydantic_core pycryptodomex; do
    tar -xzf "$work/$package.tar.gz" -C "$workspace"
  done

  cc="$bin/${t}${api}-clang"
  ffi="$workspace/ffi"
  (
    cd "$workspace/libffi-$libffi"
    CC="$cc" AR="$bin/llvm-ar" RANLIB="$bin/llvm-ranlib" CFLAGS=-fPIC \
      ./configure --host="$t" --prefix="$ffi" --enable-static --disable-shared --disable-docs
    make
    make install
  )
  (
    export CC="$cc" LDSHARED="$cc -shared" AR="$bin/llvm-ar" RANLIB="$bin/llvm-ranlib"
    export CFLAGS="-I$sdk/include/python3.13 -I$ffi/include"
    export LDFLAGS="-L$lib -L$ffi/lib -Wl,--no-as-needed -lpython3.13 -Wl,-z,max-page-size=16384"
    export PKG_CONFIG_LIBDIR="$ffi/lib/pkgconfig"
    export SETUPTOOLS_EXT_SUFFIX=".cpython-313-$t.so"
    cd "$workspace/cffi-$cffi"
    "$build_python" setup.py bdist_wheel --plat-name "$platform" -d "$out"
    cd "$workspace/pycryptodomex-$pycryptodomex"
    "$build_python" setup.py bdist_wheel --plat-name "$platform" --py-limited-api cp313 -d "$out"
  )


  # Tell PyO3 exactly which Python it builds for, rather than letting it guess
  # while cross-compiling: CPython 3.13, linked against the app's libpython
  # (Android requires an extension to name the library it needs).
  cat > "$work/pyo3-$abi.cfg" <<EOF
implementation=CPython
version=3.13
shared=true
abi3=false
lib_name=python3.13
lib_dir=$lib
pointer_width=64
build_flags=
suppress_build_script_link_lines=false
EOF

  rustup target add "$t" >/dev/null
  upper="$(echo "$t" | tr 'a-z-' 'A-Z_')"
  # 16 KB pages: Android 15 devices can use them, and Google Play requires
  # every native library in an app to be aligned for them.
  for package in "pydantic_core-$pydantic_core" "cryptography-$cryptography"; do
    src="$workspace/$package"
    env "CARGO_TARGET_${upper}_LINKER=$cc" \
      "CARGO_TARGET_${upper}_RUSTFLAGS=-C link-arg=-Wl,-z,max-page-size=16384" \
      "CC_${t//-/_}=$bin/${t}${api}-clang" \
      "AR_${t//-/_}=$bin/llvm-ar" \
      OPENSSL_LIB_DIR="$lib" OPENSSL_INCLUDE_DIR="$sdk/include" OPENSSL_STATIC=0 \
      PYO3_PYTHON="$build_python" PYO3_CONFIG_FILE="$work/pyo3-$abi.cfg" \
      PYO3_BUILD_EXTENSION_MODULE=1 \
      CARGO_TARGET_DIR="$work/target" \
      cargo build --locked --release --lib --target "$t" --manifest-path "$src/Cargo.toml"
    if [[ "$package" == cryptography-* ]]; then
      library="$work/target/$t/release/libcryptography_rust.so"
    else
      library="$work/target/$t/release/lib_pydantic_core.so"
    fi
    "$bin/llvm-strip" --strip-unneeded "$library"
    "$python" -I "$root/scripts/android_wheel.py" "$src" "$library" "$abi" "$api" "$out"
  done
done
ls -l "$out"
