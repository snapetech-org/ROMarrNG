# Upstream synchronization and fork contract

**Reviewed:** 2026-12-29 against upstream ROMarr commit [`f0594334a47858f8c565361056b94cc615fc5adf`](https://github.com/BlizzHacker/romarr/commit/f0594334a47858f8c565361056b94cc615fc5adf), the current `main` tip checked for this integration. The imported range includes the upstream 1.30–1.32 feature and hardening work plus the latest dependency and CI updates. ROMarrNG keeps its own release history and package identifiers.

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
- **Open upstream proposals:** [@fativi](https://github.com/fativi)'s RetroAchievements review follow-up [PR #864](https://github.com/BlizzHacker/romarr/pull/864) was independently adapted and verified while still open. ArrDock compatibility [PR #867](https://github.com/BlizzHacker/romarr/pull/867) by [@BlizzHacker](https://github.com/BlizzHacker) remains unshipped and is not a ROMarrNG API commitment.
