# AVELTRA Public Media

The official public library of AVELTRA media products that have been cleared for public release.

This repository is the **release and delivery layer**, not the production workspace. Editable projects, prompts, drafts, source files, experiments, internal research, private client material and credentials must remain outside this repository.

## What belongs here

- Final public-safe media products: images, Reels, Stories and carousels.
- The product registry, which identifies every released asset and its approval status.
- Publication records, which document where and when a product was actually published.
- The minimum governance and validation code needed to protect this boundary.

## Product lifecycle

Private production workspace → quality review → explicit human approval for public release → product registry → public release in this repository → publishing draft → separate publication approval → publication record.

**Public release is not the same as social publication.** An asset may be cleared for public hosting here while still unpublished on Instagram, Facebook or another channel.

## Repository map

| Path | Responsibility |
|---|---|
| `00-governance/` | Repository charter and public-release policy |
| `01-products/` | Released products and the mandatory product registry |
| `02-publication-records/` | Evidence of actual channel publications |
| `03-system/` | Product integrity validator |
| `.github/workflows/` | Automated validation on pull requests and main |

## Registry is mandatory

Every file under `01-products/` must have one row in `01-products/registry.csv`. The validator checks identity, paths, release status, approval references, product grouping, file presence and publication-record consistency. Unregistered or missing product files block validation.

Legacy files migrated from the former approved-media directory retain the explicit `LEGACY_RELEASED` classification. That label preserves historical classification; it does not invent a new approval record.

## Publication records

A registry entry proves that an asset is released to this public library. It does **not** prove that the asset was posted to a social channel. Actual publications belong in `02-publication-records/publications.csv`.

## Operating rules

- Work on a named branch and submit a reviewable pull request.
- Do not add a product before its release approval is traceable.
- Do not overwrite a released product in place; create a new version and preserve the previous record.
- Keep publication approval separate from public-release approval.
- Do not store credentials, access tokens, private client data or production source files.
- Keep one authoritative record for each product and each publication.

See [the repository charter](00-governance/repository-charter.md) and [the public-release policy](00-governance/public-release-policy.md).

## Controlled migration hold

`90-migration-hold/` contains historical publishing-route notes and sanitized test fixtures from the repository's previous role. They are **not products and not active operating instructions**. They are retained temporarily because the intended private production-repository destination has not yet been confirmed. Do not add new files there; migrate or retire this material in a separately reviewed change.
