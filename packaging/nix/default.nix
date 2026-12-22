{ pkgs ? import <nixpkgs> {} }:

let
  inherit (pkgs) lib;
  python = pkgs.python3.withPackages (ps: [ ps.requests ps.defusedxml ps.authlib ps.pycryptodomex ]);
in
pkgs.stdenvNoCC.mkDerivation rec {
  pname = "romarrng";
  version = "0.16.2";
  src = pkgs.fetchurl {
    url = "https://github.com/snapetech-org/ROMarrNG/archive/refs/tags/v${version}.tar.gz";
    hash = "sha256-F0budwxuHJ1SUZb4WxPF2m4w9soxcTIQqqwzhBbn5MU=";
  };

  nativeBuildInputs = [ pkgs.makeWrapper ];
  dontBuild = true;
  installPhase = ''
    runHook preInstall
    mkdir -p "$out/lib/romarr" "$out/libexec" "$out/bin"
    cp -r romarr "$out/lib/romarr/"
    printf '__version__ = "%s"\n' '${version}' > "$out/lib/romarr/romarr/_version.py"
    substitute ${../aur/romarrng} "$out/libexec/romarrng" \
      --replace-fail @romarr_lib@ "$out/lib/romarr" \
      --replace-fail @romarr_python@ '${python}/bin/python'
    chmod +x "$out/libexec/romarrng"
    patchShebangs "$out/libexec/romarrng"
    makeWrapper "$out/libexec/romarrng" "$out/bin/romarrng" \
      --prefix PATH : '${lib.makeBinPath [ pkgs.libarchive pkgs.coreutils ]}'
    install -Dm644 LICENSE "$out/share/licenses/romarrng/LICENSE"
    runHook postInstall
  '';

  meta = {
    description = "Find, verify and file games into your library";
    homepage = "https://github.com/snapetech-org/ROMarrNG";
    license = lib.licenses.mit;
    mainProgram = "romarrng";
    platforms = lib.platforms.linux;
  };
}
