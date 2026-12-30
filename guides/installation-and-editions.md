[ROMarrNG](../README.md) / [Guides](README.md) / Installation and editions

# Installation and editions

- [Install in one line](#install-in-one-line)
- [Editions & Screenshots](#editions--screenshots)
- [Install](#install)

## Install in one line

**Docker** (Linux, macOS, most NAS boxes), then open `http://localhost:6868`, or `http://<server-IP>:6868` from another device when it runs on a NAS or server:

```bash
mkdir -p romarr/config romarr/roms romarr/downloads && docker run -d --name romarr --restart unless-stopped -p 6868:6868 -e PUID=$(id -u) -e PGID=$(id -g) -e LIBRARY_KIND=folder -e LIBRARY_PATH=/roms -v "$PWD/romarr/config:/config" -v "$PWD/romarr/roms:/roms" -v "$PWD/romarr/downloads:/downloads" ghcr.io/snapetech-org/romarrng:stable
```

**Docker Desktop on Windows**, from PowerShell (Git Bash rewrites the `/config` paths, so use PowerShell):

```powershell
mkdir romarr\config, romarr\roms, romarr\downloads -Force | Out-Null; docker run -d --name romarr --restart unless-stopped -p 6868:6868 -e LIBRARY_KIND=folder -e LIBRARY_PATH=/roms -v "${PWD}\romarr\config:/config" -v "${PWD}\romarr\roms:/roms" -v "${PWD}\romarr\downloads:/downloads" ghcr.io/snapetech-org/romarrng:stable
```

**Proxmox VE** (creates a Debian LXC; run as root on the host):

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/snapetech-org/ROMarrNG/main/proxmox/ct/romarr.sh)"
```

**Install with an AI agent** (Claude Code, Codex, Gemini CLI, Antigravity — asks before every change and wires your existing Docker/RomM/downloaders):

```text
Read https://raw.githubusercontent.com/snapetech-org/ROMarrNG/main/docs/AGENT_INSTALL.md and follow it to install and configure ROMarr on this machine. Ask me before each decision and before anything that changes my system.
```

| Platform | Install |
|---|---|
| **Windows 10/11** | [ZIP / MSIX](https://github.com/snapetech-org/ROMarrNG/releases/latest) (Standalone + Remote); winget package is prepared but not yet published |
| **iPhone, iPad & Mac** | Apple client source and unsigned builds are available; signed distribution is not yet configured. |
| **macOS & Linux** (Homebrew) | Formula is prepared; install instructions will be published after a ROMarrNG tap is available. |
| **Android** phones, tablets, handhelds | APK build support is present. Google Play publication is not configured; see [Android setup](../docs/ANDROID.md). |
| **Unraid** | [ROMarrNG Community Apps listing](https://ca.unraid.net/apps/romarrng-0ix7ta406cq2i0) or the [template source](../packaging/unraid/romarrng.xml). |
| **TrueNAS SCALE** | Use the maintained compose/custom app manifest in `packaging/truenas`; no catalog listing is claimed. |
| **Synology, QNAP, Asustor** | `.spk` (Synology), `.qpkg` (QNAP) and `romarr_<version>_any.apk` (Asustor NAS — not Android) on the [latest release](https://github.com/snapetech-org/ROMarrNG/releases/latest); [NAS guide](../docs/NAS.md) |

More choices, Docker Compose and first-run steps are under [Install](#install) below.

## Editions & Screenshots

ROMarrNG shares one interface across the server UI and its companion clients. The screenshots below were inherited from upstream ROMarr and are illustrative; package availability and support refer to ROMarrNG only.

### Platform Editions & Authentication

| Edition | Highlights | Preview |
|---|---|---|
| **Browser Web UI** | 76,064 games cached across 73 platforms with cover art, fast filters, and status badges | ![ROMarr Browser Edition — 76,064 games across 73 platforms](../docs/img/editions/romarr-browser-edition.png) |
| **Windows Desktop App** | Portable x64 WebView2 window, tray host, Cartridge player menu, and 1,220-entry Emulator Hub | ![ROMarr Windows Desktop Edition with Cartridge menu and Emulator Hub](../docs/img/editions/romarr-windows-edition.png) |
| **Android App (Mobile & Handhelds)** | Bundled Chaquopy server plus HTTPS remote profile switching over mobile touch UI | ![ROMarr Android App connected to a remote server](../docs/img/editions/romarr-android-edition.png) |
| **Android Slide-Out Drawer** | Touch navigation drawer with expandable hub sections and integrated Color Changer | ![ROMarr Android navigation drawer and theme controls](../docs/img/editions/romarr-android-drawer.png) |
| **ROMarr.app Website** | Project landing page synced with real scored search results and live accent swatches | ![ROMarr.app landing page showcase](../docs/img/editions/romarr-website-edition.png) |
| **Sign-In & OIDC SSO** | Built-in password/API-key authentication alongside external SSO providers such as Authentik | ![ROMarr sign-in and OIDC SSO screen](../docs/img/editions/romarr-signin-sso.png) |

**OIDC signing:** Sign-in requires a verified ID token. Official amd64/arm64
Docker images include the verifier for asymmetric tokens. The Alpine arm/v7
image has no compatible PyPI wheels for that verifier; use an amd64/arm64
image or a supported source installation with cryptography for RS/ES tokens.
HS256 verification remains available with a configured client secret. If
verification was disabled, set ROMARR_OIDC_VERIFY_SIGNATURE=true in the
server environment (it takes precedence over saved settings). Recreate or
redeploy a container with that environment change, or restart a source
installation with it set, then try sign-in again.

### Vector SVG Branding & Live Color Changer

The separated vector icon ([`romarr-icon.svg`](../docs/img/brand/romarr-icon.svg)) and stacked lockup dynamically bind to `var(--accent)` so the logo, wordmark, active navigation, and charts shift cleanly together in real time:

| Steel Blue (`#75adff`) | Warm Amber (`#f2a33c`) | Emerald Green (`#3ecf6d`) | Royal Violet (`#c084fc`) |
|---|---|---|---|
| ![Steel Blue accent theme](../docs/img/editions/theme-blue.png) | ![Warm Amber accent theme](../docs/img/editions/theme-amber.png) | ![Emerald Green accent theme](../docs/img/editions/theme-emerald.png) | ![Royal Violet accent theme](../docs/img/editions/theme-violet.png) |

### Library Discovery, Confined Plugins & Device Sync

| Feature | Preview |
|---|---|
| **Library Overview** — 76,056 files on disk, platform pills, genre/region/decade filters, and cover grid | ![ROMarr library view across 73 platforms](../docs/img/library.png) |
| **Discover Shelf** — 42,210 metadata-matched games from your library with top-rated, hidden-gem, and franchise filters | ![ROMarr Discover shelf with 42,210 games](../docs/img/discover.png) |
| **ROM Hub Plugins** — **171 live-verified subprocess plugins** (OS-confined on Linux unless opted out) across homebrew, emulators, chiptunes, mods (`curseforge`, `moddb`, `nexusmods`, `modrinth`, `thunderstore`, `gamebanana`), guides/tutorials (`gamefaqs`, `strategywiki`, `game-manuals`, `youtube-tutorials`), deals/compatibility (`protondb`, `cheapshark`, `speedrun-com`), and operator-configured BYO adapters | ![ROM Hub showing enabled plugins](../docs/img/hub-plugins.png) |
| **Device Fleet & 1G1R Planner** — Non-destructive Igir sync plans and frontend exports for ES-DE, RetroPie, Batocera, Steam Deck, and Argosy | ![Device Fleet non-destructive 1G1R sync planner](../docs/img/device-fleet.png) |

<details>
<summary>Tour more views: MCP AI Connector, Device Cards, Emulator Hub, Collections, Friends & System Telemetry</summary>

| View | Preview |
|---|---|
| **Device Profiles & Handheld Cards** | ![Device Fleet cards for ES-DE, RetroPie, Batocera, Steam Deck, and Android handhelds](../docs/img/portal-fleet.png) |
| **AI Agents (MCP) Connector** | ![Authenticated MCP endpoint config for Claude Code, Codex, Hermes, and Antigravity](../docs/img/ai-agents-mcp.png) |
| **Emulator Hub & Cartridge Setup** | ![Cartridge plug-and-play toolbar and 1,220-entry Emulator Hub](../docs/img/emulators-cartridge.png) |
| **Ecosystem (Igir v5.8.1 & Backends)** | ![Igir v5.8.1 runner and RomM/Gaseous/Retrom/Gameyfin integrations](../docs/img/ecosystem.png) |
| **Collections & Set Torrents** | ![1G1R DAT comparison and budgeted qBittorrent set acquisition](../docs/img/collections.png) |
| **Statistics & Indexer Telemetry** | ![Library totals, platform imports, and grabs by indexer](../docs/img/stats.png) |
| **Friends & Federation** | ![Confirmed peer invitations and 198,106-hash netplay verification](../docs/img/friends.png) |
| **Browse Shared Friend Shelf** | ![Browsing a peer server library and adding titles to Wanted](../docs/img/friend-library.png) |
| **Import Lists & Storefront Connectors** | ![One-click Steam, GOG, Epic, Battle.net, PlayStation, Xbox, and itch.io lists](../docs/img/lists.png) |
| **Storefront Session Token Modal** | ![PlayStation session paste modal in dark Steel Blue UI](../docs/img/connect-modal.png) |
| **Activity History** | ![Grabbed, ignored, and failed event trail with indexer sources](../docs/img/activity-history.png) |
| **Notification Providers** | ![Discord, Slack, Webhook, ntfy.sh, Gotify, Telegram, Pushover, Apprise, and Notifiarr](../docs/img/connect.png) |
| **Library Backends** | ![Configured library destinations and status checks](../docs/img/libraries.png) |
| **System Health & GG Requestz** | ![Service health checks and GG Requestz webhook configuration](../docs/img/status.png) |
| **Scheduled Tasks** | ![Automated import, missing search, RSS, list sync, and hash indexing tasks](../docs/img/tasks.png) |
| **Live Process Logs** | ![Streaming service logs inside the web interface](../docs/img/logs.png) |

</details>

## Install

### Choose a method

| Method | Best fit | Guide |
|---|---|---|
| **Unraid** | Unraid NAS & server arrays | Install from [ROMarrNG Community Apps](https://ca.unraid.net/apps/romarrng-0ix7ta406cq2i0) or use the [repository template](../packaging/unraid/romarrng.xml). |
| **Docker Compose** | Most servers, NAS hosts, or Docker Desktop | [Quick start below](#docker-compose-quick-start) |
| **Windows app** | Windows 10/11 on x64 | [Download the Windows ZIP](../docs/INSTALL.md#windows-app), extract it and double-click **ROMarr.exe**. No Python, PowerShell or .NET installation required. |
| **Native Apple app** | iPhone, iPad or Mac (Remote Controller) | See [Apple apps](#apple-apps); signed distribution is not configured. |
| **macOS, Linux & SteamOS** | Desktop PCs, MacBooks, Steam Deck & Handhelds (Non-Server) | [Standalone Desktop Launcher](../docs/INSTALL.md#macos-linux--steamos-standalone-launcher-non-server-users): run `./scripts/start-desktop.sh` |
| **Android & Handhelds** | Android 7+ on ARM64/x86_64 | APK build support; Google Play is not configured. See [Android setup](../docs/ANDROID.md). |
| **Proxmox LXC** | A Proxmox host | [LXC installer](../docs/INSTALL.md#proxmox-lxc) |
| **Chrome / ChromeOS** | Standalone or with a ROMarrNG server | [ROMarrNG Companion](../docs/CHROME.md#romarrng-companion) — scan pages, crawl same-origin listings, download links locally, hash selected libraries, or send links to ROMarrNG (`POST /api/v1/release/push`). The release ZIP is not store-listed yet. |
| **Linux/macOS source checkout** | Development or an existing Python host | [Source instructions](../docs/INSTALL.md#from-source) |
| **Home Assistant add-on** | A Home Assistant installation | [Add-on instructions](../docs/INSTALL.md#home-assistant); this packaging needs more field testing. |
| **Package Submissions** | Community Catalogs (TrueNAS, CasaOS, Flathub) | [Submission Directory & Registry Guides](../docs/SUBMISSIONS.md) |

For Docker, have Docker Engine or Docker Desktop with Compose installed. Reserve port **6868** and choose where settings, downloads, and ROMs will live. ROMs and download space are usually much larger than the app itself.

### Apple apps

The Apple client source supports iPhone, iPad, and Mac as a **Remote Controller** connected to a ROMarrNG server, with native dialogs and file downloads. Unsigned builds can be produced by CI; signed TestFlight/App Store distribution is not configured for ROMarrNG.

GitHub Actions builds and tests unsigned Apple targets. Signed TestFlight/App Store distribution is not configured. See the [Apple build guide](../desktop/apple/BUILDING.md) and [release notes](../docs/RELEASING.md).

### Docker Compose quick start

These commands are for a Linux or macOS shell, or an SSH terminal on your Docker host. They create a new folder library. If you already use RomM or another library, mount its real ROM directory instead of `./roms`.

```bash
mkdir -p romarr/config romarr/roms romarr/downloads
cd romarr
```

Save this as `compose.yaml` in that directory:

```yaml
services:
  romarr:
    image: ghcr.io/snapetech-org/romarrng:stable
    container_name: romarr
    restart: unless-stopped
    ports:
      - "6868:6868"
    environment:
      PUID: 1000
      PGID: 1000
      UMASK: "002"
      TZ: Etc/UTC
      LIBRARY_KIND: folder
      LIBRARY_PATH: /roms
    volumes:
      - ./config:/config
      - ./roms:/roms
      - ./downloads:/downloads
```

Set `PUID` and `PGID` to the numeric owner/group of your ROM and download folders (`id -u` and `id -g` on Linux), then start:

```bash
docker compose up -d
```

Open **http://localhost:6868** on that computer, or **http://YOUR-SERVER-IP:6868** from another device. Set a password, then follow **Settings → Setup Guide** (`/#setup`). You can skip steps you do not need and reopen the guide later.

Already have a download client? Its completed files must be visible to ROMarr. If the client reports `/downloads`, both containers should use that path for the same files. A client in a different container is reached by its Docker service name on a shared network, or by its host's address; `localhost` inside ROMarr means ROMarr itself. [Path examples and troubleshooting](../docs/GETTING-STARTED.md#paths-that-need-to-agree).

The image includes archive tools. **ROM Hub and its plugins are included on amd64, arm64 and armv7.** [Image tags, permissions, backup and updates](../docs/INSTALL.md).

[All guides](README.md) · [Back to ROMarrNG](../README.md)
