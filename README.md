# AVELTRA Public Media

The official public library of AVELTRA media products that have been cleared for public release.

This repository is the **release and delivery layer**, not the production workspace. Editable projects, prompts, drafts, source files, experiments, internal research, private client material and credentials must remain outside this repository.

## Ecosystem position

Content is created and quality-controlled in [Aveltra Media](https://github.com/Mohamad-haghi/aveltra-media). Only final, approved, public-safe products are released here. New or unverified production methods are evaluated separately in [Aveltra Media Labs](https://github.com/Mohamad-haghi/aveltra-media-labs).

The canonical repository map and lifecycle boundaries are documented in [AVELTRA Ecosystem Architecture](https://github.com/Mohamad-haghi/aveltra-shared-foundation/blob/main/ECOSYSTEM-ARCHITECTURE.md).

## What belongs here

- Final public-safe media products: images, Reels, Stories and carousels.
- The product registry, which identifies every released asset, version and release classification.
- Release-approval records for new products.
- Publication records, which document where and when a specific product version was actually published.
- The minimum governance and validation code needed to protect this boundary.

## Product lifecycle

Private production workspace → owner-approved upload to private inbox → automated QC → standing owner-authorized Public Media transfer for Instagram Feed images → product registry → Metricool Draft → separate owner approval for channel and time → manual channel publication → publication record.

**Public release is not the same as social publication.** An asset may be cleared for public hosting here while still unpublished on Instagram, Facebook or another channel.

## Repository map

| Path | Responsibility |
|---|---|
| `00-governance/` | Repository charter and public-release policy |
| `01-products/` | Released products and the mandatory product registry |
| `02-publication-records/` | Release approvals and evidence of actual channel publications |
| `03-system/` | Product integrity validator and regression tests |
| `.github/workflows/` | Automated validation on pull requests and main |

## Registry is mandatory

Every file under `01-products/` must have one row in `01-products/registry.csv`. The validator checks identity, paths, release status, approval references, product/version grouping, file presence, carousel sequence and publication-record consistency. Unregistered or missing product files block validation. For the Instagram Feed single-image pipeline, new releases use the standing authorization marker `standing-owner-authorization-v1` after the owner has uploaded the image to the private inbox and automated QC passes. No per-image release-approval row is created. Other media types continue to follow their existing per-product approval contract until separately migrated.

A product ID remains stable across versions. All files that make up one version share the same product ID and version number; each individual file has its own asset ID. Carousel slide numbering starts at 1 and must be contiguous.

Legacy files migrated from the former approved-media directory retain the explicit `LEGACY_RELEASED` classification. That label preserves historical classification; it does not invent a new approval record or claim that a new release review was performed during migration.

## Release approval

New products outside the standing-authorized Instagram Feed image scope require one traceable approval record in `02-publication-records/release-approvals.csv`. Instagram Feed single-image releases entering through the owner-controlled private inbox use `standing-owner-authorization-v1`; source provenance, SHA-256, automated technical/brand/rights/privacy checks and the owner-upload event are recorded instead. A successful validator run confirms repository integrity, not visual quality, rights clearance, factual accuracy or owner approval. A successful validator run confirms repository integrity, not visual quality, rights clearance, factual accuracy, or owner approval.

## Publication records

A registry entry proves that an asset version is released to this public library. It does **not** prove that the asset was posted to a social channel. Actual publications belong in `02-publication-records/publications.csv` and must identify the exact product version.

## Publishing integration boundary

The Metricool procedures are documented centrally in [Shared Foundation](https://github.com/Mohamad-haghi/aveltra-shared-foundation/tree/main/integrations/metricool). Two draft-staging routes have been tested for **Instagram Story images only**: direct ChatGPT attachment and an approved Public Media asset supplied through a GitHub Raw URL. Both used draft staging with auto-publishing disabled.

These tests do not establish support for Reel video, feed carousels, multi-frame Stories, unattended scheduling, or automatic public publishing. This repository's validation workflow does not connect to Metricool and does not publish to social channels. Credentials and connected-account state are never stored here.

## Operating rules

- Work on a named branch and submit a reviewable pull request.
- Do not add a product before its applicable release authorization is traceable: a per-product approval for other formats, or `standing-owner-authorization-v1` for the owner-uploaded Instagram Feed image route.
- Do not overwrite a released product in place; create a new version and preserve the previous record.
- Keep standing Public Media transfer authorization separate from channel-publication approval. Presence in this repository never authorizes Instagram/Facebook scheduling or publication.
- Do not store credentials, access tokens, private client data or production source files.
- Keep one authoritative record for each product version and each actual publication.

See [the repository charter](00-governance/repository-charter.md) and [the public-release policy](00-governance/public-release-policy.md).
