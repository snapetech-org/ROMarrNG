[ROMarrNG](../README.md) / [Guides](README.md) / Library and game discovery

# Library and game discovery

- [A quick look](#a-quick-look)
- [Why ROMarrNG?](#why-romarrng)
  - [How ROMarr fits the game-arr ecosystem](#how-romarr-fits-the-game-arr-ecosystem)
- [What can I use it for?](#what-can-i-use-it-for)
- [What else is included?](#what-else-is-included)
- [Play with Cartridge](#play-with-cartridge)

## A quick look

| Games | Interactive Search | Wanted |
|---|---|---|
| [![Games: cover grid filtered to one platform](../docs/img/tour/games.jpg)](../docs/img/tour/games.jpg) | [![Interactive Search: every release scored, with the reasons beside it](../docs/img/tour/interactive-search.png)](../docs/img/tour/interactive-search.png) | [![Wanted: monitored games and why each search came back empty](../docs/img/tour/wanted.png)](../docs/img/tour/wanted.png) |
| **Plugins** | **Friends** | |
| [![Plugins: ROM Hub sources, guides and mods](../docs/img/tour/plugins.png)](../docs/img/tour/plugins.png) | [![Friends: share a library by invitation and match netplay by hash](../docs/img/tour/friends.png)](../docs/img/tour/friends.png) | |

## Why ROMarrNG?

If you already run Radarr or Sonarr, you know the loop: add what you want, let it search, grab the best release and file it with the right name. ROMarrNG runs that loop for games, plus the checks a ROM collection needs:

| In Radarr / Sonarr | In ROMarr |
|---|---|
| Movies / Series | Games across **80+ platforms**, from Atari 2600 to Switch, PS5, Xbox 360 and PC/Steam |
| Quality profiles | Profiles with preferred regions (or region-strict), NTSC/PAL, size limits, revisions and preferred file formats per platform |
| Release scoring | A score per release, **with the reasons printed beside it**, so you can see why one outranked another |
| Import and rename | Import **verified against No-Intro and Redump DATs** + **Strict Payload Guard** (inspects `.zip`/`.7z`/`.rar` for unexpected executables), plus optional ClamAV & VirusTotal scanning when configured; renamed cleanly when verified |
| Plex / Jellyfin library | A plain folder, or RomM, Gaseous and Retrom; exports for ES-DE, RetroPie, Batocera, Steam Deck and Android handhelds |
| Prowlarr, qBittorrent, SABnzbd, NZBGet | The same (with auto-cleanup after import), plus Debrid (**TorBox**, **Real-Debrid**, **AllDebrid**), built-in Usenet, [JDownloader 2](../docs/clients/jdownloader.md), [pyLoad-ng](../docs/clients/pyload.md), [Gopeed](../docs/clients/gopeed.md), and **171 live-verified ROM Hub plugins** (subprocess-isolated; OS-confined on Linux unless opted out) |
| Backlog & discovery | **Backlog Roulette**, **Backlog Insights & 6-month Burn-Down**, **Play Journal & personal screenshots**, **live zero-key ProtonDB + Steam Deck Verified badges**, and 11 storefront import lists (Steam, GOG owned & public wishlist, Epic, PSN, Xbox, itch.io, CSV) |
| Collections | DAT set comparison with 1G1R: what a set has that your library is missing, with staged downloads from a set torrent |

### How ROMarr fits the game-*arr ecosystem

Every game-*arr shines in its niche — [Questarr](https://github.com/Doezer/Questarr), [Gamarr](https://github.com/gamarr-app/Gamarr), and [RetroArr](https://github.com/RiDDiX/RetroArr) are great community projects. ROMarr is built to be the **all-in-one engine** when you want **both** deep retro/console preservation and modern PC/backlog workflows without running three separate servers:

- **80+ platforms + DAT integrity:** No-Intro & Redump verification, 1G1R set completion, Switch NSZ/NSP/XCI tools, and multi-disc / DLC / update organization for PS3/PS4/PS5, Switch, 3DS, Wii U, Xbox 360, and PC.
- **Full PC & Backlog Suite:** Backlog Roulette, Backlog Insights & 6-month Burn-Down, Play Journal + personal screenshots, live zero-key **ProtonDB + Steam Deck Verified** compatibility pills, and 11 storefront + CSV import lists (including Steam & GOG wishlists).
- **171 Live-Verified ROM Hub Plugins:** Subprocess-isolated plugins with per-plugin host allowlists (OS-confined on Linux unless explicitly opted out; unconfined subprocesses on Windows/macOS) across official homebrew, emulators, chiptunes, mods, guides, compatibility trackers, and operator-configured BYO adapters.
- **Malware-Hardened Imports:** Built-in **Strict Payload Guard** blocks unexpected executables inside archives before import (paired with optional ClamAV & VirusTotal).
- **Truly Native Everywhere:** Docker (amd64/arm64/armv7, SQLite or PostgreSQL), Proxmox LXC, Unraid, TrueNAS, Synology/QNAP/Asustor, Helm, **Windows Microsoft Store / Winget**, **iPhone/iPad/Mac TestFlight (standalone embedded Python)**, **Android/Handheld APK & Google Play**, and **ChromeOS / Chrome Web Store**.
- **AI-Native & Social:** Built-in **MCP server** (Claude, Codex, Gemini, Antigravity), local/cloud Chat Agent, Discord Bot, Friends & Federation netplay hash matching, and global seasonal default themes.

> [!NOTE]
> **Community & Integrations:**
> ROMarrNG supports optional integrations with [SeerrNG](../docs/SEERRNG-INTEGRATION.md), [RomM](https://github.com/rommapp/romm), and community request tools such as [GG Requestz](https://github.com/XTREEMMAK/ggrequestz). Report ROMarrNG issues in this repository.


![ROMarr interactive search, with scores and reasons beside each result](../docs/img/interactive-search-live.png)

Forks and code reuse are welcome; independent projects should use their own branding. [Attribution and branding policy](../docs/OFFICIAL-DISTRIBUTION.md#attribution-and-licensing).

**ROMarrNG is an independently maintained fork of ROMarr.** See [what ROMarr would need before it could retire](../docs/FORK_RETIREMENT.md). This repository publishes its source and release artifacts; store and community catalog submissions are tracked in [Package status](../docs/STORES.md).

## What can I use it for?

| I want to… | Start here | What you need |
|---|---|---|
| Import ROMs I already have | **Manual Import** | A destination folder and access to the source files. No indexer or download client needed. |
| Find and download a particular game | **Add New** or **Interactive Search** | A search source, a matching download client, and a destination folder. |
| Check what a collection is missing | **Collections** ([guide](../docs/COLLECTIONS.md)) | A No-Intro or Redump DAT and your local library. |
| Report a suspicious or unwanted file | **Activity → Reports & Help** | A relative library path; available scanners record evidence, quarantine is your choice. [How reporting works](../docs/REPORTING.md). |
| Connect an AI assistant | **Hub → Library Shell → AI agents (MCP)** | Your server URL and API key. [Claude, Codex, Hermes and Antigravity setup](../docs/MCP.md). |
| Chat with your own model about your library | **Hub → Chat Agent** | Ollama, an OpenAI-compatible endpoint or an Anthropic key. Searches, explains refusals and finds set gaps; asks before grabbing or changing Wanted. [How it works](../docs/CHAT-AGENT.md). |
| Discord bot | **Hub → Plugins** | Optional slash commands for library and plugin search, Wishlist requests, and AI chat. Can post GG Requestz and import activity. [Set up Discord](../docs/DISCORD.md). |
| Put your RomM library on a handheld | **Hub → Handheld Sync** | A built-in plugin, off by default: hardlinked folders for KNULLI, ROCKNIX, muOS, OnionOS, MinUI and more, pushed over SFTP, plus collection tools and audits. The RetroBridge workflow, rewritten for ROMarr. [Guide](../docs/HANDHELD-SYNC.md). |
| Send games to an emulator, frontend, FPGA console or flash cart | **Hub → Send to devices** | Built-in plugins, off by default, one per device: games laid out the way it expects, BIOS, saves and its settings files merged in. Never deletes. [Guide](../docs/SEND-TO.md). |
| Back up, offload, mount or import from cloud storage | **Settings → Cloud & File Hosts** | Google Drive, OneDrive, Dropbox, MEGA, S3 and 70+ more through rclone, or the built-in Google Drive and OneDrive. Also Rapidgator and 1fichier premium accounts and MultiUp mirrors for downloads. [Guide](../docs/CLOUD-STORAGE.md). |
| Reclaim space taken by exact duplicates | **Stats → Audit** | A local library; review the preview before moving duplicates to quarantine. Restore is available. |
| Add another game source | **Hub → Plugins** | ROM Hub, included in the Windows app and amd64/arm64 Docker images. [Details](../docs/PLUGINS.md). |
| Adopt an existing RomM collection | **Settings → Library & Hub** | Point ROMarr at RomM's roms directory, keep DAT verification automatic, and pair with [Argosy Launcher](../docs/ANDROID.md#argosy-launcher-and-frontend-integration). |
| Sync with Handhelds & Emulators | **Hub → Handheld Fleet** | Sync verified libraries to Android handhelds, Steam Deck, Batocera, RetroPie, and muOS with 1,200+ emulator presets. |

You can use a plain **folder** as your library. RomM, Gaseous, Retrom and other library integrations are optional. Your emulator or frontend plays the games; ROMarr handles finding, checking and importing files.

For the Linux desktop **Download & Play on this computer** preview with your own RomM
library and configured local emulator, see [RomM-On-Demand local play](../docs/ROMM-ON-DEMAND.md).
The native engine is [RomM-On-Demand by joonboi and contributors](https://github.com/joonboi/RomM-On-Demand) (MIT). ROMarr caches the selected game before launching it; this is not instant streaming or an installable ROM Hub plugin.

Imports can be checked against DAT checksums. The result is **verified**, **bad dump**, or **unknown**. Without a matching DAT, a file is unknown; that does not mean it is damaged. **Rename on import** can use a verified single-file ROM's DAT name while keeping its source extension; unknown filenames are retained and existing files are not overwritten. For files already in your library, use the [rename preview and rollback guide](../docs/EXISTING-LIBRARY-RENAME.md). Review each proposed change; multi-file disc sets and ambiguous matches are skipped.

## What else is included?

- Wanted lists and scheduled searches, with the reason shown when a release is rejected. A word in a game's own name, such as the "Crack" in *A Crack in Time*, no longer marks a console dump as a PC crack.
- Prowlarr, Torznab/Newznab and torrent RSS sources; external or standalone download clients (including built-in NNTP Usenet and companion [Mister Download Manager](https://github.com/anefzaoui/misterdownloadmanager) CLI/Remote BitTorrent—with exact single-file selection on release grabs—& multi-connection HTTP). TorBox and Real-Debrid can also take one game out of a MiNERVA collection torrent.
- DAT collection comparison, region/1G1R selection that follows your region order (an untagged Europe dump reads as English, as No-Intro names it), and staged acquisition from an existing qBittorrent set torrent.
- Exact duplicate audit, quarantine and restore; a preview comes before any move.
- RetroAchievements compatibility: one switch keeps SNES, NES, Game Boy, GBC, GBA, Master System, Game Gear and Genesis games on releases RetroAchievements supports. Downloads must be a supported release, Wanted → Repairs replaces an unsupported library file in one click (searching for the release, or building a supported patch from a clean base), and revision advice never trades a supported release away. [RetroAchievements guide](../docs/RETROACHIEVEMENTS.md).
- Preview-first renaming for DAT-verified single files already in a library, with a saved restore journal.
- Multiple library destinations, with the Libraries page showing which library takes every platform without its own rule; notifications, import lists and frontend exports. A zip left beside the ROM it unpacked to counts as one game in a folder library. Libraries on a NAS see less traffic: ROMarr remembers file hashes across restarts, skips the after-import check when nothing on that platform is wanted, and leaves a download waiting for review alone until its files change.
- 43 add-on connection types as built-in plugins: Matrix, Teams, Signal, email, Plex, Jellyfin, Kodi, Home Assistant, MQTT, Uptime Kuma, Loki, PagerDuty and more. [All connections](../docs/connections/README.md).
- Browse connected storefronts and ROMs, report devices, and find giveaways. [Owned games and launcher guide](../docs/OWNED-GAMES.md).
- Game pages, a wishlist that saves games without searching, and monitoring you can switch on or off later. [Monitoring guide](../docs/MONITORING.md).
- Game soundtracks found by title or picked from your music folder, uploaded into RomM's Jukebox with exact undo. [Soundtracks guide](../docs/SOUNDTRACKS.md).
- A Switch Updates & DLC report; new updates and DLC are filed inside their game's folder where RomM finds them; plus NTSC/PAL and preferred-format release preferences. [Switch guide](../docs/SWITCH-INVENTORY.md).
- NSZ to NSP conversion built in (no keys needed, every NCA verified), on demand from the Switch page or on import, plus NSP/XCI compression with your own keys through nsz. [NSZ tools](../docs/SWITCH-NSZ.md).
- Switch package tools that replace Switch Army Knife: XCI/XCZ/NSP/NSZ conversions (NSP to XCI with your own keys), merging a game with its updates and DLC, splitting and joining for FAT32, firmware extraction and verification. [Switch package tools](../docs/SWITCH-TOOLS.md).
- Base game, update and DLC handling for PlayStation 3/4/5, PSP, Vita, 3DS, Wii U, Switch, Xbox 360 and PC: search tells packs, updates and DLC apart, requests can ask for the update and DLC too, and imports file `<Title>/`, `update/` and `dlc/` the way RomM reads them. [Updates and DLC guide](../docs/UPDATES-AND-DLC.md).
- Xbox 360 games as ISO or in the formats RGH/JTAG consoles and Xenia load from a drive: Games on Demand, Xbox Live Arcade and NXE-install packages (`<TitleID>/00007000/…` with their `.data` parts) and extracted `default.xex` folders. These import as a folder with their layout kept intact; when a download holds an ISO as well, the ISO is imported.
- ZIP, 7z, RAR and compressed TAR downloads, read without extracting unsafe paths.
- PS4, PS5 and PS Vita search/import formats, with [explicit playback and installation limits](../docs/MODERN-CONSOLES.md).

Source access, available files, credentials and platform support vary. Check the result and the task history; a configured connection does not guarantee a particular game is available.

## Play with Cartridge

**Cartridge** is the dedicated player ecosystem for self-hosted game libraries, connecting seamlessly to [RomM](https://romm.app) or directly to **ROMarr's embedded RomM-API backend**. While ROMarr finds, verifies, and organizes your files, Cartridge provides controller-first frontends to browse, sync saves, and launch games across your screens:

| Platform | Client | Best Fit | Features & Downloads |
|---|---|---|---|
| **Windows** | [Cartridge for Windows](https://github.com/BlizzHacker/Cartridge) | Desktop PCs, laptops, and Windows handhelds (ROG Ally, Legion Go) | Embedded RomM console player, standalone window, no external browser required. [Download Portable EXE](https://github.com/BlizzHacker/romarr/releases/download/v1.8.0/Cartridge-Windows-Portable-0.2.0-x64.exe) or visit [BlizzHacker/Cartridge](https://github.com/BlizzHacker/Cartridge). |
| **Xbox** | [Cartridge for Xbox](https://github.com/BlizzHacker/Cartridge) | Xbox Series X\|S and Xbox One consoles | Native UWP/WebView2 gamepad experience, big-screen TV navigation, and EmulatorJS cores. Available on [Microsoft Store (App ID: 9MXC51W17LH4)](https://apps.microsoft.com/detail/9MXC51W17LH4) and [BlizzHacker/Cartridge](https://github.com/BlizzHacker/Cartridge). |
| **Android** | [Cartridge for Android](https://github.com/BlizzHacker/Cartridge) | Retro handhelds (Odin 2, Retroid Pocket, Anbernic), Android TV, tablets, phones | Gamepad-native launcher with bidirectional save-sync, rich metadata, on-demand downloads, and automated emulator handoff to RetroArch, Dolphin, PPSSPP, and NetherSX2. [Download APK from Releases](https://github.com/BlizzHacker/Cartridge/releases) or visit [BlizzHacker/Cartridge](https://github.com/BlizzHacker/Cartridge). |

You can use Cartridge alongside your existing setup or keep using your favorite frontend (Playnite, LaunchBox, ES-DE, Pegasus). The Windows desktop app's **Cartridge** menu and the setup guides link to all three clients.

[All guides](README.md) · [Back to ROMarrNG](../README.md)
