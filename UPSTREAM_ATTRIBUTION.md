# Upstream source attribution

This ledger publicly credits the initial 48-record audit from [BlizzHacker/romarr](https://github.com/BlizzHacker/romarr), then records later upstream synchronization, feature, security, and packaging sources with their own dispositions.

The linked people made their reports, suggestions, discussions, or code contributions to the upstream project. This is source credit only: it does not claim that they contributed directly to this fork, endorsed it, or participated in the fork integration. Fork maintainers adapted, integrated, or verified the resulting behavior separately.

This reproduces the complete repository audit in release-facing form. “Existing coverage” includes behavior inherited from upstream; “Implemented/adapted” identifies behavior integrated separately in ROMarrNG.

## Credited ROMarr sources

Each disposition is retained so credit does not overstate what the fork changed.

- [PR #1](https://github.com/BlizzHacker/romarr/pull/1) — “Say which side of the volume mount has to match the download client,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #2](https://github.com/BlizzHacker/romarr/issues/2) — “Proxmox Script Error,” opened upstream by [@Azilroka](https://github.com/Azilroka). Audit disposition: **Existing coverage**.
- [PR #3](https://github.com/BlizzHacker/romarr/pull/3) — “Default to port 6868, because 7878 is Radarr's,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #4](https://github.com/BlizzHacker/romarr/pull/4) — “Stop a path-mapping test failing on another thread's log,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #5](https://github.com/BlizzHacker/romarr/pull/5) — “Every game, every platform: remove the disc-based exclusion,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #6](https://github.com/BlizzHacker/romarr/pull/6) — “Set the standard: authenticate, index anything, and prove the file is right,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #7](https://github.com/BlizzHacker/romarr/pull/7) — “Fix qBittorrent 5.x login and import all ROMs from multi-ROM archives,” opened upstream by [@m3](https://github.com/m3). Audit disposition: **Existing coverage**.
- [issue #8](https://github.com/BlizzHacker/romarr/issues/8) — “Error 401 (Unauthorized) - "Send your key as the X-Api-Key header",” opened upstream by [@AltraumArkhein](https://github.com/AltraumArkhein). Audit disposition: **Existing coverage**.
- [PR #9](https://github.com/BlizzHacker/romarr/pull/9) — “chore: add CodeRabbit configuration,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #10](https://github.com/BlizzHacker/romarr/issues/10) — “Plugins in the docker,” opened upstream by [@bluecalx4](https://github.com/bluecalx4). Audit disposition: **Existing coverage**.
- [issue #11](https://github.com/BlizzHacker/romarr/issues/11) — “Deluge Support,” opened upstream by [@shopsD](https://github.com/shopsD). Audit disposition: **Existing coverage**.
- [PR #12](https://github.com/BlizzHacker/romarr/pull/12) — “Fix ROM Hub confinement in Docker,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #13](https://github.com/BlizzHacker/romarr/pull/13) — “Fix empty plugin catalogue in Docker,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #14](https://github.com/BlizzHacker/romarr/pull/14) — “Fix expired qBittorrent sessions without a ROMarr restart,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #15](https://github.com/BlizzHacker/romarr/issues/15) — “Docker plugin installs fail: missing git and invalid Archive.org v0.4.0 ref,” opened upstream by [@duduke](https://github.com/duduke). Audit disposition: **Existing coverage**.
- [PR #16](https://github.com/BlizzHacker/romarr/pull/16) — “Fix Docker plugin installation failures,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #17](https://github.com/BlizzHacker/romarr/issues/17) — “Inconsistant file permissions between container and host,” opened upstream by [@AbbieGorlovWebster](https://github.com/AbbieGorlovWebster). Audit disposition: **Existing coverage**.
- [issue #18](https://github.com/BlizzHacker/romarr/issues/18) — “No Connection to GGRequestz,” opened upstream by [@AbbieGorlovWebster](https://github.com/AbbieGorlovWebster). Audit disposition: **Existing coverage**.
- [PR #19](https://github.com/BlizzHacker/romarr/pull/19) — “Fix GG Requestz request delivery setup,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #20](https://github.com/BlizzHacker/romarr/pull/20) — “Preserve media bind-mount permissions,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #21](https://github.com/BlizzHacker/romarr/issues/21) — “Zero DATs Loaded,” opened upstream by [@DaFr0n](https://github.com/DaFr0n). Audit disposition: **Existing coverage**.
- [issue #22](https://github.com/BlizzHacker/romarr/issues/22) — “Decompression & validation for non-native files for DAT verification,” opened upstream by [@Ronald-Diemicke](https://github.com/Ronald-Diemicke). Audit disposition: **Existing coverage**.
- [issue #23](https://github.com/BlizzHacker/romarr/issues/23) — “Solution for Switch catalogging?,” opened upstream by [@Ronald-Diemicke](https://github.com/Ronald-Diemicke). Audit disposition: **Implemented/adapted**.
- [issue #24](https://github.com/BlizzHacker/romarr/issues/24) — “interactive search using hub with archive.org,” opened upstream by [@tiagofcp](https://github.com/tiagofcp). Audit disposition: **Implemented/adapted**.
- [issue #25](https://github.com/BlizzHacker/romarr/issues/25) — “Allow removing a title from Wanted without importing it,” opened upstream by [@Jordfoz16](https://github.com/Jordfoz16). Audit disposition: **Existing coverage**.
- [issue #26](https://github.com/BlizzHacker/romarr/issues/26) — “Persist the download queue across restarts,” opened upstream by [@Jordfoz16](https://github.com/Jordfoz16). Audit disposition: **Existing coverage**.
- [issue #27](https://github.com/BlizzHacker/romarr/issues/27) — “Blocklist stalled or failed downloads and grab the next release,” opened upstream by [@Jordfoz16](https://github.com/Jordfoz16). Audit disposition: **Existing coverage**.
- [PR #28](https://github.com/BlizzHacker/romarr/pull/28) — “Persist the queue, allow dropping a request, and retire dead downloads,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #29](https://github.com/BlizzHacker/romarr/pull/29) — “docs: describe failed-download handling, and cut 0.9.0,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #30](https://github.com/BlizzHacker/romarr/issues/30) — “Unable to pull the docker image,” opened upstream by [@Stono](https://github.com/Stono). Audit disposition: **Public manifests verified; fork references correct**.
- [issue #31](https://github.com/BlizzHacker/romarr/issues/31) — “GitHub Container Repository OCI Image is not found,” opened upstream by [@Windows98SE-dev](https://github.com/Windows98SE-dev). Audit disposition: **Public manifests verified; fork references correct**.
- [PR #32](https://github.com/BlizzHacker/romarr/pull/32) — “Changed repo name in docker-compose.yml,” opened upstream by [@Windows98SE-dev](https://github.com/Windows98SE-dev). Audit disposition: **Public manifests verified; fork references correct**.
- [issue #33](https://github.com/BlizzHacker/romarr/issues/33) — “webhooks seem to be broken,” opened upstream by [@Ant1695](https://github.com/Ant1695). Audit disposition: **Implemented/adapted**.
- [issue #34](https://github.com/BlizzHacker/romarr/issues/34) — “1G1R collection planner ignores nested library layout (Structure B),” opened upstream by [@GitHubber1312](https://github.com/GitHubber1312). Audit disposition: **Existing coverage**.
- [issue #35](https://github.com/BlizzHacker/romarr/issues/35) — “pip install playwright doesn't work in the unraid docker container,” suggested to upstream ROMarr by [@Ant1695](https://github.com/Ant1695). ROMarrNG independently adapted the report by bundling Playwright and Chromium in the standard image for local browser downloads. This records @Ant1695's contribution to the upstream project; it does not imply a direct contribution to or endorsement of ROMarrNG. Audit disposition: **Implemented/adapted**.
- [PR #36](https://github.com/BlizzHacker/romarr/pull/36) — “fix: Unraid browser edition, working connection tests, nested-library planner,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [issue #37](https://github.com/BlizzHacker/romarr/issues/37) — “Collections: strict region filtering and configurable fan-translation languages,” opened upstream by [@GitHubber1312](https://github.com/GitHubber1312). Audit disposition: **Implemented/adapted**.
- [issue #38](https://github.com/BlizzHacker/romarr/issues/38) — “Completed downloads never import when the torrent name differs from the indexer title (queue matches by name, not hash),” opened upstream by [@STiXzoOR](https://github.com/STiXzoOR). Audit disposition: **Implemented/adapted**.
- [issue #39](https://github.com/BlizzHacker/romarr/issues/39) — “RomM library goes unreadable ~30 min after start: expired token gets HTTP 500 from RomM 5.3.1, re-auth only triggers on 401,” opened upstream by [@STiXzoOR](https://github.com/STiXzoOR). Audit disposition: **Existing coverage**.
- [issue #40](https://github.com/BlizzHacker/romarr/issues/40) — “Expose ROM Hub plugin search in Interactive Search (plugins can be enabled but are never used),” opened upstream by [@LarryGF](https://github.com/LarryGF). Audit disposition: **Implemented/adapted**.
- [issue #41](https://github.com/BlizzHacker/romarr/issues/41) — “hub.py sets ROM_HUB_ALLOW_UNSANDBOXED=1 unconditionally at import,” opened upstream by [@LarryGF](https://github.com/LarryGF). Audit disposition: **Existing coverage**.
- [PR #42](https://github.com/BlizzHacker/romarr/pull/42) — “fix(import): match finished downloads to the queue by id before title,” opened upstream by [@bharvey42](https://github.com/bharvey42). Audit disposition: **Implemented/adapted**.
- [PR #43](https://github.com/BlizzHacker/romarr/pull/43) — “fix(romm): re-authenticate when RomM 5.3.1 reports a dead token as HTTP 500,” opened upstream by [@bharvey42](https://github.com/bharvey42). Audit disposition: **Existing coverage**.
- [PR #44](https://github.com/BlizzHacker/romarr/pull/44) — “fix(hub): stop pinning ROM_HUB_ALLOW_UNSANDBOXED=1 at import,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Existing coverage**.
- [PR #45](https://github.com/BlizzHacker/romarr/pull/45) — “feat(collections): strict region filtering and configurable fan-translation languages,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Implemented/adapted**.
- [PR #46](https://github.com/BlizzHacker/romarr/pull/46) — “feat(hub): expose ROM Hub plugin search in Interactive Search with staged import,” opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). Audit disposition: **Implemented/adapted**.
- [PR #47](https://github.com/BlizzHacker/romarr/pull/47) — “fix(ui): remove stray backslash line-continuations that break the web UI script,” opened upstream by [@p4xel](https://github.com/p4xel). Audit disposition: **Implemented/adapted**.
- [issue #48](https://github.com/BlizzHacker/romarr/issues/48) — “Dashboard is completely non-interactive: invalid JS line-continuation backslashes in ui.py break the inline script,” opened upstream by [@MandoMain](https://github.com/MandoMain). Audit disposition: **Implemented/adapted**.

_Historical issue/PR audit: 48 source records through 2026-11-09. Upstream synchronization snapshot added 2026-12-14._

## Upstream synchronization snapshot (2026-12-14)

- [Upstream commit `a0b1a0ac111a0401453cd49b55719ab0baff7cf9`](https://github.com/BlizzHacker/romarr/commit/a0b1a0ac111a0401453cd49b55719ab0baff7cf9) — upstream `main` synchronization snapshot, committed by [@BlizzHacker](https://github.com/BlizzHacker). ROMarrNG integrated the current upstream application tree, including desktop/mobile clients, additional integrations and download clients, UI improvements, and package definitions. The upstream project supplied this source; ROMarrNG independently reconciled it with the fork's SeerrNG API, authentication, state and packaging contracts. This credits the snapshot commit and does not claim that its committer authored every included change or contributed directly to ROMarrNG.

- The same upstream snapshot also informed ROMarrNG's compatibility corrections for complete DAT-verified multi-file imports, preserved package layouts, Switch folder-library identity, console package detection, and catalog backup routing. ROMarrNG independently corrected and verified these seams against its own import, library and SeerrNG contracts; the snapshot author is credited for the upstream commit, not as a direct contributor to this fork.

The commit range contains many upstream changes. Existing source records above retain their individual issue/PR authors and dispositions; the upstream changelog and commit history remain the source for other upstream work not individually cited here.

### Non-shipped or pending dispositions

- Upstream Google Play, TestFlight/App Store, Microsoft Store, Unraid, Homebrew and other store identities and listings: **not adopted**. ROMarrNG has separate package identities; new store jobs are gated until fork-owned registrations and signing are ready.
- Upstream OpenSSF compliance evidence, store submission claims, and maintainer/support channels: **not adopted** as ROMarrNG claims. They were removed or rewritten for this fork.
- Upstream proposals and issue/PR ideas not explicitly selected in the migrated implementation: **not individually reviewed and not claimed as implemented**.
- ROMarrNG SeerrNG integration contract and scoped provider authentication: **retained and maintained by this fork**; upstream generic integration behavior does not supersede the dedicated contract.
- [PR #684](https://github.com/BlizzHacker/romarr/pull/684) — [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid), contributed the standalone and remote Chrome Companion upstream. ROMarrNG independently adapted the page scanner, crawler, local download flow, and optional `/api/v1/release/push` handoff. **Shipped** in ROMarrNG Companion.
- [PR #686](https://github.com/BlizzHacker/romarr/pull/686) — [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid), contributed the standalone ChromeOS app upstream. ROMarrNG independently adapted its local library hashing and standalone flows into the Companion extension. **Shipped**.
- [PR #687](https://github.com/BlizzHacker/romarr/pull/687) — [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid), contributed store publishing automation upstream. ROMarrNG independently adapted package building and release attachment with fork-owned names; external submissions remain gated until ROMarrNG listings and credentials are configured. **Build and release asset shipped; store submissions pending**.
- [PR #688](https://github.com/BlizzHacker/romarr/pull/688) — [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid), contributed the upstream browser package workflow fix. ROMarrNG independently adapted and verified the workflow for the fork's release asset and gated store jobs. **Shipped**.
- [PR #685](https://github.com/BlizzHacker/romarr/pull/685) — [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid), contributed the upstream Chrome Store README listing. **Not shipped**: its item ID belongs to upstream ROMarr. ROMarrNG has no configured Chrome Web Store listing; the README links to ROMarrNG documentation and release ZIP instead. A fork-owned listing remains pending and is not implied by this attribution.
- [PR #689](https://github.com/BlizzHacker/romarr/pull/689) — [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid), contributed the upstream change that lets macOS jobs continue when public macOS runners cannot be acquired. ROMarrNG independently adopted the same temporary hosted-runner behavior; Linux and Windows checks remain required. **Shipped in CI**.
- [CodeQL alert #252](https://github.com/BlizzHacker/romarr/security/code-scanning/252) — upstream ROMarr's automated double-escaping alert, fixed through [PR #690](https://github.com/BlizzHacker/romarr/pull/690) by [@BlizzHacker](https://github.com/BlizzHacker), with co-author [@badkid](https://github.com/badkid). ROMarrNG independently adopted single-pass HTML entity decoding and kept all Chrome Web Store publisher, item, and credential values fork-configured. **Shipped**.

## Download screening

- [PR #68](https://github.com/BlizzHacker/romarr/pull/68) — [@0zLloen](https://github.com/0zLloen) contributed streamed ClamAV checks before import to upstream ROMarr. ROMarrNG independently adapted the pre-import check and holds transfers when ClamAV cannot scan them.
- [PR #169](https://github.com/BlizzHacker/romarr/pull/169) — [@BlizzHacker](https://github.com/BlizzHacker) contributed upstream import screening with VirusTotal and private snapshots. ROMarrNG independently adapted hash lookups and screening of the private copy used for completed-download imports.

### Reviewed upstream behavior outside this release

- [PR #68](https://github.com/BlizzHacker/romarr/pull/68) — [@0zLloen](https://github.com/0zLloen) contributed an oversized-stream exception upstream. ROMarrNG holds incomplete scans for review, so that exception was declined.
- [PR #169](https://github.com/BlizzHacker/romarr/pull/169) — [@BlizzHacker](https://github.com/BlizzHacker) contributed upstream scanner integrations for emulator installation and manual imports. Those workflows and the Defender and MWM providers are outside the completed-download screening scope.

## Embedded Switch identification — additional format and design sources

The feature requested directly for ROMarrNG on 2026-12-07 is independently
implemented. The sources below informed its file layouts, cryptographic
handling and distinction between a ticket's ID and a package's content type;
they are not additional ROMarr issue/PR records and are not included in the
48-record audit count above.

- [Switchbrew](https://switchbrew.org/wiki/Main_Page) community documentation:
  [tickets](https://switchbrew.org/wiki/Ticket),
  [NCA](https://switchbrew.org/wiki/NCA), and
  [CNMT](https://switchbrew.org/wiki/CNMT) format references.
- [@SciresM](https://github.com/SciresM)'s
  [hactool](https://github.com/SciresM/hactool): reference implementations of
  container layouts and NCA sector/counter handling.
- [@Atmosphere-NX](https://github.com/Atmosphere-NX)'s
  [content metadata definitions](https://github.com/Atmosphere-NX/Atmosphere/blob/master/libraries/libstratosphere/include/stratosphere/ncm/ncm_content_meta.hpp):
  CNMT content types, extended headers and declared sizes.
- [@nicoboss](https://github.com/nicoboss)'s
  [NSZ format specification](https://github.com/nicoboss/nsz/blob/master/docs/formats.md):
  preserved container structure and unchanged NCA header prefixes in NCZ.
- [@rommapp](https://github.com/rommapp)'s
  [argosy-sigil Switch documentation](https://github.com/rommapp/argosy-sigil/blob/main/docs/platforms/switch.md):
  design reference for keyless ticket identification, keyed manifest reading,
  and bundled-update ambiguity. No argosy-sigil dependency is introduced.

These authors contributed to their respective projects; the references do not
imply participation in or endorsement of ROMarrNG. No source files or keys from
these projects are bundled by this feature.

## Upstream synchronization through 2026-12-28

ROMarrNG independently integrated, adapted, or verified the upstream changes
listed below against the fork's own APIs, state, security boundaries, and
packages. Each person or bot listed contributed or suggested the item to
upstream ROMarr. These records do not imply that anyone contributed directly
to or endorsed ROMarrNG.

### Features, fixes, and security behavior

| Upstream source | Upstream author | Kind | Behavior independently brought into ROMarrNG |
|---|---|---|---|
| [PR #691](https://github.com/BlizzHacker/romarr/pull/691) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | App Store mode blocks built-in downloads unless a download plugin is installed. The app behavior is adopted; upstream store registration and submission are not. |
| [PR #698](https://github.com/BlizzHacker/romarr/pull/698), [#699](https://github.com/BlizzHacker/romarr/pull/699), [#706](https://github.com/BlizzHacker/romarr/pull/706), [#720](https://github.com/BlizzHacker/romarr/pull/720) | [@stewartspicer](https://github.com/stewartspicer) | PRs | Xbox 360 Games on Demand, XBLA, and extracted XEX layouts; folder-library covers; identified game titles; and one multi-disc game with discs shown together. |
| [PR #701](https://github.com/BlizzHacker/romarr/pull/701) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Serves the correct ROMarr icon when the PWA is added to an iOS home screen. |
| [PR #703](https://github.com/BlizzHacker/romarr/pull/703), [#705](https://github.com/BlizzHacker/romarr/pull/705) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Requires verified OIDC tokens, ships the verifier in Docker, and pins embedded Igir semver to 7.8.6; ROMarrNG retains its own scoped authentication and state contract. |
| [PR #707](https://github.com/BlizzHacker/romarr/pull/707), [#712](https://github.com/BlizzHacker/romarr/pull/712), [#713](https://github.com/BlizzHacker/romarr/pull/713), [#721](https://github.com/BlizzHacker/romarr/pull/721), [#782](https://github.com/BlizzHacker/romarr/pull/782) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Fixes floating chat controls and Hub history sync; guides RomM, ROM Hub, and GG Requestz setup; discovers local features and plugins; refreshes the community link; and adds the downloader-plugin UI. ROMarrNG uses its own community and support URLs. |
| [PR #711](https://github.com/BlizzHacker/romarr/pull/711) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Adds the local RomM-On-Demand Download & Play preview. It remains opt-in and is not represented as a published store feature. |
| [PR #714](https://github.com/BlizzHacker/romarr/pull/714) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Bounds browser connections and redacts errors from remote endpoints. |
| [PR #715](https://github.com/BlizzHacker/romarr/pull/715) | [@spikewombat](https://github.com/spikewombat) | PR | Matches LaunchBox titles without accents. |
| [Issue #740](https://github.com/BlizzHacker/romarr/issues/740) and [PR #741](https://github.com/BlizzHacker/romarr/pull/741) | [@Bigotacon](https://github.com/Bigotacon) suggested the issue; [@BlizzHacker](https://github.com/BlizzHacker) opened the PR | Issue and PR | Preserves a ROM Hub plugin's platform on unrestricted Interactive Search results. |
| [Issue #744](https://github.com/BlizzHacker/romarr/issues/744) and [PR #751](https://github.com/BlizzHacker/romarr/pull/751) | [@EmreWest](https://github.com/EmreWest) suggested the issue; [@BlizzHacker](https://github.com/BlizzHacker) opened the PR | Issue and PR | Adds alternative and localized titles to search and title matching. |
| [PR #717](https://github.com/BlizzHacker/romarr/pull/717), [#732](https://github.com/BlizzHacker/romarr/pull/732) | [@xtamtamx](https://github.com/xtamtamx) | PRs | Fixes platform filtering in mixed libraries, keeps source totals current, and preserves export fields. |
| [PR #719](https://github.com/BlizzHacker/romarr/pull/719) | [@TenchiMisaki](https://github.com/TenchiMisaki) | PR | Hardens integration TLS and artifact downloads. ROMarrNG independently rechecked those paths against its integration authentication rules. |
| [PR #722](https://github.com/BlizzHacker/romarr/pull/722), [#742](https://github.com/BlizzHacker/romarr/pull/742), [#743](https://github.com/BlizzHacker/romarr/pull/743), [#750](https://github.com/BlizzHacker/romarr/pull/750), [#803](https://github.com/BlizzHacker/romarr/pull/803) | [@TenchiMisaki](https://github.com/TenchiMisaki) contributed #722, #742, #743, and #803; [@BlizzHacker](https://github.com/BlizzHacker) opened #750 | PRs | Refreshes System Health, records scan outcomes, and bounds Library Doctor descriptor scans. |
| [PR #723](https://github.com/BlizzHacker/romarr/pull/723) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Retries source metadata across existing quota pools. |
| [PR #728](https://github.com/BlizzHacker/romarr/pull/728) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Recognizes Batocera Amiga platform-folder aliases. |
| [PR #729](https://github.com/BlizzHacker/romarr/pull/729) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Reports full audit coverage while retaining the last good index. |
| [PR #730](https://github.com/BlizzHacker/romarr/pull/730) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Adds a read-only DAT hashing benchmark for developers. |
| [PR #733](https://github.com/BlizzHacker/romarr/pull/733), [#734](https://github.com/BlizzHacker/romarr/pull/734), [#735](https://github.com/BlizzHacker/romarr/pull/735) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Sorts platform labels naturally, queues DAT verification across systems, and pilots two readers for loose PS2 ISO files. |
| [PR #737](https://github.com/BlizzHacker/romarr/pull/737), [#738](https://github.com/BlizzHacker/romarr/pull/738) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Persists Send To preferences and adds Flycast, Hatari, openMSX, and xemu targets. |
| [PR #739](https://github.com/BlizzHacker/romarr/pull/739), [#760](https://github.com/BlizzHacker/romarr/pull/760), [#781](https://github.com/BlizzHacker/romarr/pull/781), [#817](https://github.com/BlizzHacker/romarr/pull/817) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Adds JDownloader, pyLoad, Gopeed, and browser-download plugins; moves downloaders to a plugin-first loader; and adds strict payload checks. ROMarrNG independently retained its opt-in plugin policy and release identities. |
| [PR #745](https://github.com/BlizzHacker/romarr/pull/745), [PR #746](https://github.com/BlizzHacker/romarr/pull/746), [PR #754](https://github.com/BlizzHacker/romarr/pull/754), [PR #757](https://github.com/BlizzHacker/romarr/pull/757) | [@fraygox](https://github.com/fraygox) contributed the NZB refusal and failed-download reports; [@BlizzHacker](https://github.com/BlizzHacker) opened #754 and #757 | PRs | Stops grabbing when an indexer refuses an NZB, backs off repeatedly failing games, and keeps deferred requests waiting through RSS. |
| [PR #747](https://github.com/BlizzHacker/romarr/pull/747), [#748](https://github.com/BlizzHacker/romarr/pull/748) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Accepts a set-list number prefix before a title and chooses the newest file when same-name, same-version DAT entries tie. |
| [PR #753](https://github.com/BlizzHacker/romarr/pull/753), [#756](https://github.com/BlizzHacker/romarr/pull/756) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Ships PostgreSQL and MariaDB drivers, supports TLS in `ROMARR_DATABASE_URL`, and exercises real database TLS refusals in CI. |
| [PR #759](https://github.com/BlizzHacker/romarr/pull/759) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Adds Instant Play for plugin results and tracks NZBGet job IDs. |
| [PR #761](https://github.com/BlizzHacker/romarr/pull/761) | [@TenchiMisaki](https://github.com/TenchiMisaki) | PR | Hardens SMTP relay handling and improves companion reliability. |
| [PR #762](https://github.com/BlizzHacker/romarr/pull/762) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Ships ROM Hub 4846b5a with client and plugin proof. ROMarrNG independently pins and verifies its current ROM Hub archive. |
| [PR #770](https://github.com/BlizzHacker/romarr/pull/770), [#771](https://github.com/BlizzHacker/romarr/pull/771), [#772](https://github.com/BlizzHacker/romarr/pull/772), [#774](https://github.com/BlizzHacker/romarr/pull/774), [#775](https://github.com/BlizzHacker/romarr/pull/775), [#776](https://github.com/BlizzHacker/romarr/pull/776), [#783](https://github.com/BlizzHacker/romarr/pull/783), [#784](https://github.com/BlizzHacker/romarr/pull/784) | [@fraygox](https://github.com/fraygox) | PRs | Stabilizes queue row identity and database writes, stores state records in tables, refuses unreadable job lists as empty, applies review fixes, and skips updates that change nothing. ROMarrNG reconciled the database representation with SeerrNG request history. |
| [PR #777](https://github.com/BlizzHacker/romarr/pull/777) | [@juicebox6030](https://github.com/juicebox6030) | PR | Lists installable Wii U titles in folder libraries. |
| [PR #778](https://github.com/BlizzHacker/romarr/pull/778), [#812](https://github.com/BlizzHacker/romarr/pull/812), [#813](https://github.com/BlizzHacker/romarr/pull/813) | [@stewartspicer](https://github.com/stewartspicer) | PRs | Shows Monitor/search progress, adds bulk retry and download status, accepts Xbox 360 disc sets, avoids blocklisting running downloads, and shows Usenet progress. |
| [Issue #769](https://github.com/BlizzHacker/romarr/issues/769), [Issue #773](https://github.com/BlizzHacker/romarr/issues/773), and [PR #780](https://github.com/BlizzHacker/romarr/pull/780) | [@Ant1695](https://github.com/Ant1695) reported both issues; [@BlizzHacker](https://github.com/BlizzHacker) opened the PR | Issues and PR | Follows public Prowlarr redirects for NZBGet and retries Hydra 403 responses with a browser user agent. |
| [PR #785](https://github.com/BlizzHacker/romarr/pull/785) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Displays the real Hydra source name in Interactive Search. |
| [PR #786](https://github.com/BlizzHacker/romarr/pull/786), [#792](https://github.com/BlizzHacker/romarr/pull/792), [#797](https://github.com/BlizzHacker/romarr/pull/797), [#798](https://github.com/BlizzHacker/romarr/pull/798) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Adds scoped plugin session cookies, isolates unauthenticated OAuth callbacks, remediates code-scanning findings, and fixes archive option injection and quadratic title-parser ReDoS. ROMarrNG independently checked these changes against its plugin and authentication boundaries. |
| [PR #794](https://github.com/BlizzHacker/romarr/pull/794), [#795](https://github.com/BlizzHacker/romarr/pull/795) | [@BlizzHacker](https://github.com/BlizzHacker) opened #794; [@stewartspicer](https://github.com/stewartspicer) opened #795 | PRs | Adds bulk removal for Monitored/Wishlist entries, click feedback, and a Back to Search action. |
| [PR #804](https://github.com/BlizzHacker/romarr/pull/804) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Resolves save-path and subfolder mappings and explains missing collection mounts. |
| [PR #807](https://github.com/BlizzHacker/romarr/pull/807) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Throttles TorBox API use, unpacks NNTP archive bundles, and fixes MiNERVA folder matching. |
| [PR #811](https://github.com/BlizzHacker/romarr/pull/811) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Passes a `file:`-prefixed, mode-0600 temporary password file to bundletool. |
| [PR #815](https://github.com/BlizzHacker/romarr/pull/815) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Adds location-aware seasonal default themes. |
| [PR #819](https://github.com/BlizzHacker/romarr/pull/819) | [@TiddlyQwert](https://github.com/TiddlyQwert) | PR | Removes completed SABnzbd jobs after import. |
| [PR #822](https://github.com/BlizzHacker/romarr/pull/822) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Adds ProtonDB and Steam Deck badges, backlog insights, GOG wishlist/CSV import, and an AI Agent install path. |
| [PR #823](https://github.com/BlizzHacker/romarr/pull/823), [#835](https://github.com/BlizzHacker/romarr/pull/835), [#841](https://github.com/BlizzHacker/romarr/pull/841) | [@BlizzHacker](https://github.com/BlizzHacker) | PRs | Ignores live state artifacts during update preflight, reads the pinned ROM Hub requirement from its lock input, and verifies Proxmox dependencies and ROM Hub against release hashes. ROMarrNG retained its fork-specific atomic updater and rollback behavior. |
| [PR #824](https://github.com/BlizzHacker/romarr/pull/824) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Parallelizes per-indexer and Archive.org search fan-out and adds the Prowlarr Other toggle. |
| [PR #829](https://github.com/BlizzHacker/romarr/pull/829) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Allows native DOS archive binaries and role-mode state callbacks. |
| [PR #831](https://github.com/BlizzHacker/romarr/pull/831) | [@TenchiMisaki](https://github.com/TenchiMisaki) | PR | Removes trailing blank lines from tests. |
| [PR #833](https://github.com/BlizzHacker/romarr/pull/833), [#834](https://github.com/BlizzHacker/romarr/pull/834) | [@TiddlyQwert](https://github.com/TiddlyQwert) | PRs | Blocklists a finished download with no ROM for its platform and refuses a release whose files belong to another console. |
| [PR #836](https://github.com/BlizzHacker/romarr/pull/836) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Unifies live download progress across downloaders. |
| [PR #840](https://github.com/BlizzHacker/romarr/pull/840) | [@BlizzHacker](https://github.com/BlizzHacker) | PR | Adds iOS packaging work, MiNERVA matching, and queue progress. The upstream store identity is not adopted. |
| [PR #846](https://github.com/BlizzHacker/romarr/pull/846) | [@hdphuc201](https://github.com/hdphuc201) | PR | Shows which Prowlarr indexers ROMarr searches. |
| [Issue #842](https://github.com/BlizzHacker/romarr/issues/842), [Issue #843](https://github.com/BlizzHacker/romarr/issues/843), [Issue #844](https://github.com/BlizzHacker/romarr/issues/844), and [PR #847](https://github.com/BlizzHacker/romarr/pull/847) | [@mrain1p](https://github.com/mrain1p) reported #842 and #843; [@GeneralK08](https://github.com/GeneralK08) reported #844; [@BlizzHacker](https://github.com/BlizzHacker) opened #847 | Issues and PR | Fixes collection tags, C64 `.nib` imports, accented soundtrack upload names, and console evidence for PC/ISO files. |

### Dependency, CI, and packaging sources

| Upstream source | Upstream author | Kind | Behavior and ROMarrNG disposition |
|---|---|---|---|
| [PR #692](https://github.com/BlizzHacker/romarr/pull/692), [#763](https://github.com/BlizzHacker/romarr/pull/763), [#850](https://github.com/BlizzHacker/romarr/pull/850) | [dependabot[bot]](https://github.com/apps/dependabot) | Dependency PRs | Updates the ClusterFuzzLite Python builder. #692 and #763 are superseded by #850; ROMarrNG carries the latest builder pin. |
| [PR #693](https://github.com/BlizzHacker/romarr/pull/693), [#764](https://github.com/BlizzHacker/romarr/pull/764), [#852](https://github.com/BlizzHacker/romarr/pull/852) | [dependabot[bot]](https://github.com/apps/dependabot) | Dependency PRs | Updates Android UI Automator, Gradle, and AndroidX Core. ROMarrNG carries the current Android dependency updates. |
| [PR #694](https://github.com/BlizzHacker/romarr/pull/694), [#766](https://github.com/BlizzHacker/romarr/pull/766), [#779](https://github.com/BlizzHacker/romarr/pull/779) | [dependabot[bot]](https://github.com/apps/dependabot) | Dependency PRs | Updates Playwright, pyee, and the Python dependency group. ROMarrNG's browser/runtime locks are rebuilt from its pinned input; Playwright 1.65.3 is superseded by the fork's 1.66.0 lock. |
| [PR #695](https://github.com/BlizzHacker/romarr/pull/695) | [dependabot[bot]](https://github.com/apps/dependabot) | Dependency PR | Updates Atheris from 2.3.0 to 3.1.0; ROMarrNG also locks the HTTP closure imported by the fuzzer. |
| [PR #709](https://github.com/BlizzHacker/romarr/pull/709), [#710](https://github.com/BlizzHacker/romarr/pull/710) | [@TenchiMisaki](https://github.com/TenchiMisaki) | CI PRs | Caches pinned Chaquopy targets, bounds Maven retries, and restores ARM64 Android plugin startup. |
| [PR #724](https://github.com/BlizzHacker/romarr/pull/724) | [@BlizzHacker](https://github.com/BlizzHacker) | Test PR | Stabilizes Java and ROM patch fixture startup on Windows. |
| [PR #749](https://github.com/BlizzHacker/romarr/pull/749), [#755](https://github.com/BlizzHacker/romarr/pull/755), [#758](https://github.com/BlizzHacker/romarr/pull/758) | [@BlizzHacker](https://github.com/BlizzHacker) | CI/security PRs | Refreshes OS package layers with security floors and scans the image digests produced by Docker attempts. |
| [PR #849](https://github.com/BlizzHacker/romarr/pull/849), [#851](https://github.com/BlizzHacker/romarr/pull/851), [#854](https://github.com/BlizzHacker/romarr/pull/854), [#855](https://github.com/BlizzHacker/romarr/pull/855) | [dependabot[bot]](https://github.com/apps/dependabot) | Dependency and CI PRs | Updates the Python base image, Node image, cryptography, and scanning actions. ROMarrNG independently applies the matching base/action pins and cryptography 51.0.1 locks. |
| [PR #767](https://github.com/BlizzHacker/romarr/pull/767) | [dependabot[bot]](https://github.com/apps/dependabot) | CI dependency PR | Earlier actions group update; its overlapping pins are superseded by #855. |

### Not shipped or superseded

- Upstream release/version and store-package PRs [#704](https://github.com/BlizzHacker/romarr/pull/704), [#708](https://github.com/BlizzHacker/romarr/pull/708), [#716](https://github.com/BlizzHacker/romarr/pull/716), [#768](https://github.com/BlizzHacker/romarr/pull/768), [#787](https://github.com/BlizzHacker/romarr/pull/787), [#789](https://github.com/BlizzHacker/romarr/pull/789), [#791](https://github.com/BlizzHacker/romarr/pull/791), [#796](https://github.com/BlizzHacker/romarr/pull/796), [#799](https://github.com/BlizzHacker/romarr/pull/799), [#800](https://github.com/BlizzHacker/romarr/pull/800), [#802](https://github.com/BlizzHacker/romarr/pull/802), [#805](https://github.com/BlizzHacker/romarr/pull/805), [#806](https://github.com/BlizzHacker/romarr/pull/806), [#808](https://github.com/BlizzHacker/romarr/pull/808), [#809](https://github.com/BlizzHacker/romarr/pull/809), [#814](https://github.com/BlizzHacker/romarr/pull/814), [#816](https://github.com/BlizzHacker/romarr/pull/816), [#821](https://github.com/BlizzHacker/romarr/pull/821), [#825](https://github.com/BlizzHacker/romarr/pull/825), [#827](https://github.com/BlizzHacker/romarr/pull/827), [#837](https://github.com/BlizzHacker/romarr/pull/837), and [#838](https://github.com/BlizzHacker/romarr/pull/838) were opened upstream by [@BlizzHacker](https://github.com/BlizzHacker). They change ROMarr's release versions and upstream store/NAS package identities. ROMarrNG keeps its own package IDs and prepares its own 0.17.0 release.
- Upstream's Playwright 1.65.3 pin from [PR #694](https://github.com/BlizzHacker/romarr/pull/694) is superseded by ROMarrNG's 1.66.0 runtime lock.
- The upstream issue [#857](https://github.com/BlizzHacker/romarr/issues/857) was an automated RomM contract failure caused by checking a ROM row before RomM attached file rows. [PR #860](https://github.com/BlizzHacker/romarr/pull/860), opened upstream by [@BlizzHacker](https://github.com/BlizzHacker), waits for the file rows. ROMarrNG independently adapted that wait and added a regression test while the upstream PR was still open. This is a test-harness correction, not evidence that RomM 5.5.2 is broken.
- Earlier proposals and upstream listing claims not explicitly included above remain **not adopted** unless the fork's code and tests demonstrate otherwise. Upstream author attribution does not mean those proposals are implemented.
