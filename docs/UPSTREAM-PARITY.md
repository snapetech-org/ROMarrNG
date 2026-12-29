# Upstream synchronization and fork contract

**Reviewed:** 2026-12-29 against upstream ROMarr commit [`d2c53c320e7030ce6535d868cf972c587b6fb94e`](https://github.com/BlizzHacker/romarr/commit/d2c53c320e7030ce6535d868cf972c587b6fb94e), the current `main` tip checked for this integration. The imported range includes the upstream 1.30–1.32 feature and hardening work plus the latest dependency, CI, search, and API updates. ROMarrNG keeps its own release history and package identifiers.

The migration takes current upstream code as the base where implementations overlapped, then restores ROMarrNG-only routes, authentication scope, state behavior, and UI/API compatibility where upstream lacks the fork contract. Conflicts were assessed at the file/hunk level; obsolete fork-only code was removed when the upstream implementation superseded it.

## ROMarrNG contract retained

- SeerrNG uses the dedicated `/api/integration/seerrng/v1` contract (with the existing `/api/v1/integration` compatibility routes), its provider-scoped API key, bounded request bodies, rate limits, idempotent dispatch, and request-scoped asset behavior. See [SeerrNG integration](SEERRNG-INTEGRATION.md).
- ROMarrNG uses independent application and package IDs, release versions, container ownership, support URLs, and store targets. Upstream store IDs and credentials are not reused.
- ROMarrNG's supported security fixes, localization data, runtime contracts, and state compatibility remain part of the fork even where upstream has newer implementation code.

## Upstream features adopted

The current baseline brings upstream client applications, additional download clients and integrations, new package formats, UI and workflow improvements, platform metadata, and security fixes. ROMarrNG independently reconciles these changes with its SeerrNG contract, local authentication and state behavior, package identities, and release workflow. Source authors and behaviors adopted or declined by the fork are credited in [UPSTREAM_ATTRIBUTION.md](../UPSTREAM_ATTRIBUTION.md); this parity note does not claim upstream authors contributed directly to ROMarrNG.

## Non-shipped and pending

- **App stores and signed mobile builds:** pending fork-owned registrations and signing configuration.
- **Community catalogs:** manifests are prepared but have not been accepted merely by appearing in this repository.
- **Upstream policy/compliance worksheets and listing claims:** upstream-specific claims were removed or relabeled as non-shipped.
- **Upstream proposals not selected during the merge:** listed with an explicit disposition in [UPSTREAM_ATTRIBUTION.md](../UPSTREAM_ATTRIBUTION.md); their presence in upstream history is not a claim that ROMarrNG ships them.
- **Recent upstream changes:** RetroAchievements follow-up [PR #864](https://github.com/BlizzHacker/romarr/pull/864), ArrDock-compatible counters [PR #867](https://github.com/BlizzHacker/romarr/pull/867), and Archive.org/search behavior [PR #870](https://github.com/BlizzHacker/romarr/pull/870) are now merged upstream and independently integrated. Platform evidence still requires an Archive.org plugin that supplies `requested_platform`; the preinstalled v0.4.1 does not.
- **Upstream release numbers:** [PR #871](https://github.com/BlizzHacker/romarr/pull/871) bumps upstream package versions to 1.32.2. ROMarrNG retains its own package identity and release number.
