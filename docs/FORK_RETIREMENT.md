# What still binds ROMarrNG to its fork

**Reviewed:** 2026-12-29 against upstream ROMarr [`f0594334a47858f8c565361056b94cc615fc5adf`](https://github.com/BlizzHacker/romarr/commit/f0594334a47858f8c565361056b94cc615fc5adf), authored by [@TenchiMisaki](https://github.com/TenchiMisaki).

This upstream sync brings the Xbox 360 layouts, multi-disc libraries, folder
covers, downloader clients, live queue progress, database tables, and other
features that an earlier parity report marked as missing. That report's
feature gaps and version counts are superseded and were removed.

## Fork-specific contracts

- **SeerrNG integration:** ROMarrNG owns the `/api/integration/seerrng/v1`
  contract and its compatibility routes, provider-scoped credentials, request
  lifecycle, rate limits, and state records. Upstream's generic integration
  behavior does not replace this contract.
- **Authentication and state:** ROMarrNG keeps its local sign-in, OIDC
  verification, database and file-state migration behavior, encryption
  controls, and request history. Any upstream state change must preserve these
  records and pass the fork's persistence tests.
- **Product identity:** ROMarrNG has independent package IDs, store listings,
  release assets, container ownership, support links, and signing credentials.
  Upstream release versions and store identities are not adopted.

The candidate sync is not a retirement decision. Consider retiring the fork
only after SeerrNG can use an equivalent upstream contract, the request and
state history migrate without loss, and the fork's package identities have a
planned destination. The upstream source and every adopted or declined change
are tracked in [UPSTREAM_ATTRIBUTION.md](../UPSTREAM_ATTRIBUTION.md).

The published ROMarrNG 0.16.2 release predates this sync candidate. Treat
release status and installed-package compatibility separately from this
working tree until its review and release gates pass.
