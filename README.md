# AVELTRA Public Media

The official public library of AVELTRA media products cleared for public hosting.

## Repository role

This repository is the **output destination only**, not the production workspace or automation runtime. The active automation runs in [Aveltra Media](https://github.com/Mohamad-haghi/aveltra-media). New capabilities are developed and tested in [Aveltra Media Labs](https://github.com/Mohamad-haghi/aveltra-media-labs).

The single authoritative end-to-end plan is [AVELTRA Unified Automation Execution Plan](https://github.com/Mohamad-haghi/aveltra-media/blob/main/docs/AVELTRA-AUTOMATION-EXECUTION-PLAN.md). This repository's charter and release policy are specialized destination controls and must not create a competing lifecycle or approval model.

## What belongs here

- Final public-safe media products: Feed images, Carousels, Stories and Reels.
- Product registry identifying every released asset and version.
- Applicable release-authorization records.
- Publication records for actual, provider-confirmed social publications.
- Minimum governance and validation code needed to protect this boundary.

## Release authorization model

Every file under `01-products/` must have one row in `01-products/registry.csv`. Product IDs remain stable across versions; each file has a unique asset ID; carousel sequence is contiguous and starts at 1.

- **Feed single image:** existing `standing-owner-authorization-v1` applies after the owner has reviewed and uploaded the exact image to the private `aveltra-media` inbox and automated checks pass.
- **Carousel, Story, Reel and other families:** before private intake, the owner authorizes the exact immutable package/version for transfer to this repository conditional on passing automated release gates. That evidence is recorded at intake and is used to create the product-specific release-approval row. No second owner approval is requested after QC.
- Missing or unverifiable authorization, provenance, rights, privacy or technical evidence blocks transfer.
- Legacy migrated files retain `LEGACY_RELEASED`; do not infer a new approval from that historical classification.

**Validator compatibility gate:** The current validator requires `visual_qc=PASS` for an `APPROVED` product-specific release row. That legacy field cannot be used to imply human visual review when no post-render review occurred. Before enabling non-Feed automated release, update and test the validator/record contract to allow `visual_qc=NA` with an explicit reason and require a separate machine-verifiable visual/brand QC receipt. Until then, non-Feed automated transfer is blocked. Never write a fabricated PASS or reviewer.

## Publication boundary

Presence in Public Media means the product is released for public hosting; it does not mean it was published on Instagram/Facebook.

- Do not require a Metricool Draft intermediate.
- After the owner reviews the Public Media product, create a real Metricool queue item only on explicit owner instruction.
- New queue items use `autoPublish=false`.
- Previously owner-authorized scheduled items are historical exceptions; do not modify them or reuse their authorization.
- Add to `02-publication-records/publications.csv` only after the provider confirms actual publication.

## Repository map

| Path | Responsibility |
|---|---|
| `00-governance/` | Repository charter and destination release policy |
| `01-products/` | Released products and mandatory product registry |
| `02-publication-records/` | Release authorizations and actual publication evidence |
| `03-system/` | Product integrity validator and regression tests |
| `.github/workflows/` | Automated validation |

## Operating rules

- Do not add drafts, source projects, private assets, test fixtures, internal research, or credentials.
- Do not overwrite released files in place; create a new version.
- A successful validator run confirms repository integrity, not visual quality, factual accuracy, rights interpretation, privacy, or social publication.
- Keep one authoritative record for each product version and each actual publication.
- Governance changes use a named branch and pull request.
