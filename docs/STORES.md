# ROMarrNG stores and packages

This is the ROMarrNG package status. A manifest or build workflow does not imply an external listing is live. Upstream ROMarr accounts, listings, package IDs and pull requests are not ROMarrNG channels.

| Channel | ROMarrNG package identity | Status |
|---|---|---|
| GitHub Releases | `snapetech-org/ROMarrNG` | Primary release channel. |
| GHCR | `ghcr.io/snapetech-org/romarrng` | Container release channel. |
| Unraid Community Apps | `ROMarrNG` | [Published listing](https://ca.unraid.net/apps/romarrng-0ix7ta406cq2i0); source template: [`packaging/unraid/romarrng.xml`](../packaging/unraid/romarrng.xml). |
| Android | `org.snapetech.romarrng` | App and APK build support is present; Google Play publication is disabled until ROMarrNG has its own listing and `ROMARRNG_PLAY_STORE_READY=true`. |
| Apple | `org.snapetech.romarrng` | Client source and unsigned CI builds are present; App Store Connect publishing is disabled until the fork has its own listing and `ROMARRNG_APPLE_STORE_READY=true`. |
| Microsoft Store | `Snapetech.ROMarrNG.Desktop` | MSIX build support is present; Store publication is disabled until ROMarrNG has its own product ID and `ROMARRNG_MS_STORE_READY=true`. |
| winget | `Snapetech.ROMarrNG` | Manifest is prepared under `packaging/winget`; submission requires release artifact validation and a ROMarrNG-owned package entry. |
| Homebrew | `romarr` formula | Formula is prepared; publishing requires the ROMarrNG tap `snapetech-org/homebrew-romarrng` and `ROMARRNG_HOMEBREW_TAP_READY=true`. |
| Flatpak / other NAS / appliance packages | See [`packaging/`](../packaging/) | Manifests and build recipes are at varying maturity; no external catalog listings are claimed for these channels. |

## NAS installation options

Check the [NAS guide](NAS.md) and the assets attached to your release before installing. These files describe installation options and do not establish vendor approval.

| Platform | Repository files |
|---|---|
| Synology | [SPK recipe and Container Manager template](../packaging/synology/) |
| QNAP | [QPKG recipe and Container Station template](../packaging/qnap/) |
| Asustor | [APK recipe and Portainer template](../packaging/asustor/) |
| TerraMaster | [Compose template](../packaging/terramaster/) |
| UGREEN | [Compose template](../packaging/ugreen/) |
| openmediavault | [Compose template](../packaging/openmediavault/) |
| ZimaOS and CasaOS | [App template](../packaging/casaos/) |
| TrueNAS SCALE | [App configuration](../packaging/truenas/) |
| Unraid | [Published Community Apps listing](https://ca.unraid.net/apps/romarrng-0ix7ta406cq2i0); [container template](../packaging/unraid/) |
| Umbrel | [App files](../packaging/umbrel/) |

## Release checks

The release pipeline renders package versions and checksums from the actual ROMarrNG release assets. Store publication jobs stay disabled until a ROMarrNG-owned listing is registered, the corresponding repository variables and secrets are configured, and the identity has been verified. Do not copy upstream IDs, signing keys, seller accounts, or repository targets into this fork.

For contribution and support, use this repository's [issues](https://github.com/snapetech-org/ROMarrNG/issues) and [release notes](https://github.com/snapetech-org/ROMarrNG/releases).
