# <img src="docs/img/brand/romarr-icon.svg" alt="" width="44" height="40" align="absmiddle"> ROMarrNG

![ROMarrNG — Find, verify and organize your game library](docs/img/brand/romarr-hero-banner.jpg)

ROMarrNG is an independently maintained fork of ROMarr: the *arr for games.

Find games, verify ROMs, and import them into your library.

**New here?** Start with [one system and one game](docs/FIRST-GAME.md). ROMarrNG finds and organizes; an emulator plays. RomM is an optional library frontend. You can bring files you already own or connect search sources when you are ready.

**Using SeerrNG?** ROMarrNG provides a dedicated SeerrNG integration API and scoped provider key. See [SeerrNG integration](docs/SEERRNG-INTEGRATION.md) for setup and security details.

[![Tests and images](https://github.com/snapetech-org/ROMarrNG/actions/workflows/docker.yml/badge.svg)](https://github.com/snapetech-org/ROMarrNG/actions/workflows/docker.yml)
[![Release](https://img.shields.io/github/v/release/snapetech-org/ROMarrNG)](https://github.com/snapetech-org/ROMarrNG/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/snapetech-org/ROMarrNG/total)](https://github.com/snapetech-org/ROMarrNG/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![GHCR](https://img.shields.io/badge/ghcr.io-snapetech-org%2Fromarrng-2496ED?logo=docker&logoColor=white)](https://github.com/snapetech-org/ROMarrNG/pkgs/container/romarr)

**Chrome & ChromeOS:** [ROMarrNG Companion](docs/CHROME.md) can scan pages and optionally send links to your server. Its ZIP ships with ROMarrNG releases; it is not listed in either store yet.

**If ROMarrNG saves you time, [give it a ⭐ on GitHub](https://github.com/snapetech-org/ROMarrNG/stargazers).** Stars are how other self-hosters find it.

<a href="docs/readme/library.webp"><img src="docs/readme/library.webp" width="100%" alt="ROMarrNG library showing game covers, disk counts and five platforms" /></a>

[Browse the same library on a phone](docs/readme/mobile.webp)

**[Install](guides/installation-and-editions.md#install)** · **[First setup](docs/GETTING-STARTED.md)** · **[SeerrNG integration](docs/SEERRNG-INTEGRATION.md)** · **[Android app](docs/ANDROID.md)** · **[Desktop clients](desktop/)** · **[Plugins](docs/PLUGINS.md)** · **[Roadmap](ROADMAP.md)** · **[Releases](https://github.com/snapetech-org/ROMarrNG/releases)** · **[Package status](docs/STORES.md)** · **[Privacy](docs/PRIVACY.md)**

[First setup](docs/GETTING-STARTED.md) · [Documentation](guides/support-and-development.md#help-and-documentation) · [Releases](https://github.com/snapetech-org/ROMarrNG/releases) · [Community](guides/support-and-development.md#community--support) · [Contribute](guides/support-and-development.md#contribute) · [All guides](guides/README.md)

## Start with a single system

| Goal | First step |
| --- | --- |
| Scan files you already have | [First game](docs/FIRST-GAME.md) and [manual import](#get-your-first-result) |
| Check an import before it reaches the library | [Download screening](docs/download-screening.md) |
| Connect another app | [SeerrNG](docs/SEERRNG-INTEGRATION.md) or [Cartridge](guides/library-and-game-discovery.md#play-with-cartridge) |
| Choose a client | [Editions and screenshots](guides/installation-and-editions.md#editions--screenshots) · [Android](docs/ANDROID.md) · [Browser extension](docs/CHROME.md) |
| Extend the server | [Plugin setup](docs/PLUGINS.md) and [feature inventory](docs/CAPABILITIES.md) |

## Install

Use the [full installation guide](guides/installation-and-editions.md#install) for Docker Compose and platform-specific setup. Check [package status](docs/STORES.md) before choosing a store build. The [NAS guide](docs/NAS.md) covers device-specific packages and storage paths. An existing library should have a separate backup before any bulk import.

Review the [privacy guide](docs/PRIVACY.md) and restrict access to the Web UI before adding accounts or provider keys. Use an empty test folder first, especially if another application also manages the library.

## Install in one line

Choose a [Docker, PowerShell or Proxmox example](guides/installation-and-editions.md#install-in-one-line) for your host. Read the volume mappings and exposed ports before running the command. The default Docker example serves the application at `http://localhost:6868`.

## Get your first result

**Already have ROMs?** Put one file in the mounted downloads folder, open **Manual Import**, and scan `/downloads`. Check the platform and verification result before pressing **Import**. [Walkthrough](docs/GETTING-STARTED.md#import-a-rom-you-already-have).

**Want automatic downloads?** Add a library, a download client and a search source in **Setup Guide**. Use **Interactive Search** for your first game so you can inspect the results before grabbing one. Follow it through **Queue** and **History**. [Walkthrough](docs/GETTING-STARTED.md#find-and-download-a-game).

**Want plugins?** Open **Hub → Plugins**, choose a plugin, click **Install**, and add a **ROM Hub** download client for searchable plugins. ROM Hub is the plugin host; each plugin adds a particular source or capability. [Available examples and exact steps](docs/PLUGINS.md). To see every feature and plugin in one list, open **Hub → All Capabilities**. [Capability directory](docs/CAPABILITIES.md).

## Works with

[![GG Requestz](https://img.shields.io/badge/Companion-GG_Requestz-8A2BE2?logo=gamepad&logoColor=white)](https://github.com/XTREEMMAK/ggrequestz)
[![RomM Ecosystem](https://img.shields.io/badge/Ecosystem-RomM-blue?logo=gamepad&logoColor=white)](https://github.com/rommapp/romm)
[![Argosy Compatible](https://img.shields.io/badge/Frontend-Argosy_Launcher-purple?logo=android&logoColor=white)](https://github.com/rommapp/argosy-launcher)
[![r/romm](https://img.shields.io/badge/Reddit-r%2Fromm-FF4500?logo=reddit&logoColor=white)](https://www.reddit.com/r/romm)
[![r/arr](https://img.shields.io/badge/Reddit-r%2Farr-FF4500?logo=reddit&logoColor=white)](https://www.reddit.com/r/arr)

[![Android APK](https://img.shields.io/badge/Android-Download_APK-2EA043?style=for-the-badge&logo=android&logoColor=white)](https://github.com/snapetech-org/ROMarrNG/releases/latest)

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=snapetech-org/ROMarrNG&type=Date)](https://star-history.com/#snapetech-org/ROMarrNG&Date)

[Why ROMarrNG?](guides/library-and-game-discovery.md#why-romarrng) · [Fork history](docs/FORK_RETIREMENT.md) · [Roadmap](ROADMAP.md) · [Support](SUPPORT.md)

## Guides

<a id="a-quick-look"></a><a id="how-romarr-fits-the-game-arr-ecosystem"></a><a id="play-with-cartridge"></a><a id="what-can-i-use-it-for"></a><a id="what-else-is-included"></a><a id="why-romarrng"></a>

**[Library and game discovery](guides/library-and-game-discovery.md)**

<a id="apple-apps"></a><a id="choose-a-method"></a><a id="docker-compose-quick-start"></a><a id="editions--screenshots"></a><a id="library-discovery-confined-plugins--device-sync"></a><a id="platform-editions--authentication"></a><a id="vector-svg-branding--live-color-changer"></a>

**[Installation and editions](guides/installation-and-editions.md)**

<a id="acknowledgements"></a><a id="community--support"></a><a id="contribute"></a><a id="help-and-documentation"></a><a id="whats-new"></a>

**[Support and development](guides/support-and-development.md)**

[Documentation index](docs/README.md) · [Changelog](CHANGELOG.md) · [Report a security issue](SECURITY.md) · [Contribute](CONTRIBUTING.md) · [Attribution](NOTICE) · [License](LICENSE) · [Issues](https://github.com/snapetech-org/ROMarrNG/issues)
