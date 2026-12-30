[ROMarrNG](../README.md) / [Guides](README.md) / Support and development

# Support and development

- [What's new](#whats-new)
- [Community & Support](#community--support)
- [Help and documentation](#help-and-documentation)
- [Contribute](#contribute)

## What's new

Read the [latest stable release](https://github.com/snapetech-org/ROMarrNG/releases/latest) for current changes and downloads, or browse the [release history](https://github.com/snapetech-org/ROMarrNG/releases) for earlier updates. Completed downloads can be checked before import; see [download screening](../docs/download-screening.md). Optional plugins use the upstream [ROM Hub catalog and plugin API](https://github.com/BlizzHacker/rom-hub/blob/master/docs/PLUGINS.md).

## Community & Support

- **Issues and feature requests:** [ROMarrNG on GitHub](https://github.com/snapetech-org/ROMarrNG/issues).
- **Security:** Read the [security policy](../SECURITY.md) for private vulnerability reporting.
- **Discord:** Join the [ROMarr community Discord server](https://discord.gg/ZVzTpDjNV7) for release help, plugin tips, and troubleshooting. You can also ask a public question in [GitHub Discussions](https://github.com/snapetech-org/ROMarrNG/discussions).

## Help and documentation

| Need | Read |
|---|---|
| First setup and a successful import | [Getting started](../docs/GETTING-STARTED.md) |
| Usenet providers, indexers and failed searches | [Usenet setup and troubleshooting](../docs/USENET.md) |
| Docker Desktop, NAS mounts and slow library scans | [NAS library guide](../docs/NAS-LIBRARIES.md) |
| Safely rename existing library files | [Preview, selection and rollback guide](../docs/EXISTING-LIBRARY-RENAME.md) |
| Installation, Windows, backups, updates and environment variables | [Install guide](../docs/INSTALL.md) |
| Update channels, Nightly requirements and PR previews | [Update channels guide](../docs/UPDATE-CHANNELS.md) |
| Everything ROMarr can do, in one searchable list | [Capability directory](../docs/CAPABILITIES.md) |
| Plugin availability and installation | [ROM Hub guide](../docs/PLUGINS.md) |
| Homepage and Homarr dashboard setup | [Dashboard widgets](../docs/DASHBOARD-WIDGETS.md) |
| API, library routing, players and browser downloads | [Feature reference](../docs/FEATURES.md) |
| Current work and requested features | [Roadmap](../ROADMAP.md) |
| Test evidence and known validation gaps | [Proof notes](../docs/PROOF.md) — dated records, not a guarantee for every integration |

If something fails, [open an issue](https://github.com/snapetech-org/ROMarrNG/issues/new) with your ROMarr version, install method, the action you tried, and the relevant error or log. Remove passwords, API keys and webhook URLs. Existing-install settings are changed in the UI; most connection environment variables only seed the first run.

## Contribute

Bug reports, documentation fixes and integration field reports are welcome. Read [CONTRIBUTING.md](../CONTRIBUTING.md) first. For code changes, install the [source environment](../docs/INSTALL.md#from-source), install `pytest`, and run `python -m pytest tests/ -q`. The [CI workflow](../.github/workflows/docker.yml) runs the suite and image smoke checks. How releases are scanned, signed and verified is in [docs/SUPPLY-CHAIN.md](../docs/SUPPLY-CHAIN.md).

Source plugins live in [ROM Hub](https://github.com/BlizzHacker/rom-hub); see its [contribution guide](https://github.com/BlizzHacker/rom-hub/blob/master/CONTRIBUTING.md). ROMarr's API schema is available at `/api/v1/openapi.json` on your own install.

Help translate the interface on [Hosted Weblate](https://hosted.weblate.org/projects/romarr/interface/). See the [translation guide](../docs/TRANSLATING.md) for locale rules and review.

### Acknowledgements

Thanks to the library, emulator and preservation projects ROMarr works with, and to [Radarr](https://github.com/Radarr/Radarr), [Sonarr](https://github.com/Sonarr/Sonarr), [Questarr](https://github.com/Doezer/Questarr) and [gamarr](https://github.com/JeremiahM37/gamarr) for ideas and familiar workflows.

NSZ to NSP conversion is built in and needs no keys; its file layouts follow [nsz](https://github.com/nicoboss/nsz) by Nico Bosshard and Blake Warner (MIT), with no nsz code included. Compressing to NSZ with your own `prod.keys` runs nsz itself when you install it: see [Switch NSZ tools](../docs/SWITCH-NSZ.md).

Batch decompression and opt-in Switch NSZ/XCZ compression hand files to [Compressatorium](https://github.com/pacnpal/compressatorium) by pacnpal over its HTTP API, through the preinstalled [Compressatorium plugin](https://git.romarr.app/romarr/rom-hub-compressatorium); no Compressatorium code is included.

Before converting a library, ROMarr can preview the format each player wants, flag multi-disc playlists and companion files, estimate the saving, and verify every output before any original is touched: see [Converting a library](../docs/CONVERSION.md). Its recommendations were written with reference to [rom-converto](https://github.com/DevYukine/rom-converto) by DevYukine (MIT).

ScreenScraper and SteamGridDB metadata are ported from MIT-licensed [RetroArr](https://github.com/RiDDiX/RetroArr), Copyright (c) 2026 RetroArr.

Demo and executable refusals, Usenet minimum age and retention, and complete-edition detection follow the behaviour of [Gamarr](https://github.com/gamarr-app/Gamarr); no Gamarr code is included.

Signed webhooks, notification links and NZB detection in Torznab feeds follow the behaviour of [Questarr](https://github.com/Doezer/Questarr); no Questarr code is included.

Standalone direct HTTP and BitTorrent downloads use [Mister Download Manager](https://github.com/anefzaoui/misterdownloadmanager) by anefzaoui (GPL-3.0-or-later), run as a separate program or over its Remote HTTPS API, with its settings in the optional external [Mister Download Manager plugin](https://git.moveweight.com/BlizzHacker/rom-hub-mdm); no Mister Download Manager code is included.
The preinstalled [Arcade Punks plugin](https://git.moveweight.com/BlizzHacker/rom-hub-arcade-punks) searches [Arcade Punks](https://www.arcadepunks.com)' public catalogue, and ROMarr downloads the NZB, torrent, Mega and Rapidgator links its members paste ([guide](../docs/ARCADE-PUNKS.md)); no Arcade Punks content is included.

Soundtracks, the Switch report, wishlist monitoring and plugin start-up hardening build on MIT-licensed work from [romarrng](https://github.com/Squeaks72/romarrng), Copyright (c) 2026 MOVE WEIGHT.

MIT — [LICENSE](../LICENSE). ROMarr is an independent project and is not endorsed by its integrations.

[All guides](README.md) · [Back to ROMarrNG](../README.md)
