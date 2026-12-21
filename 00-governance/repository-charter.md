# AVELTRA Public Media — Repository Charter

**Authority:** The [AVELTRA Unified Automation Execution Plan](https://github.com/Mohamad-haghi/aveltra-media/blob/main/docs/AVELTRA-AUTOMATION-EXECUTION-PLAN.md) is the single source for end-to-end automation architecture and lifecycle decisions. This charter defines this repository's role only.

## Mission

Maintain one authoritative, public-facing library of AVELTRA media products covered by the applicable owner authorization and required automated release checks.

## Responsibilities

1. Store final public-release files only.
2. Maintain a product registry identifying every released product, version, file, authorization reference and known provenance.
3. Maintain traceable release-authorization records.
4. Maintain a separate record of actual publications on external channels.
5. Enforce the repository boundary through automated validation.

## Outside this repository

Editable/source projects, raw exports, prompts, generation recipes, templates, automation code, drafts, rejected variants, unapproved content, internal research, private client information, credentials, and technical test fixtures belong elsewhere.

## Relationship to other workspaces

- `aveltra-media` is the active automation runtime and private production workspace.
- `aveltra-media-labs` is the isolated development and test environment.
- This repository is the destination for valid released products only.

For the existing Instagram Feed single-image route, the owner's upload of the reviewed exact image to the private inbox is the per-image authorization signal; the existing standing authorization permits transfer after automated checks pass.

For other media families, the owner must authorize the exact immutable package/version for Public Media transfer before private intake. The verified pre-intake authorization is recorded in the release-approval ledger and travels with the product. Once the automated technical/security/rights/privacy gates pass, transfer does not require a second owner approval.

Public Media hosting does not authorize Metricool queueing or social publication. New Metricool queue items require explicit owner instruction and must have auto-publishing disabled.

## Record ownership

- `01-products/registry.csv` is the authoritative index of released product files.
- `02-publication-records/release-approvals.csv` is the authoritative product-specific authorization ledger for formats outside the Feed standing-authorization scope.
- `02-publication-records/publications.csv` is the authoritative log of actual channel publications.
- Governance documents define destination rules; operational notes must not silently override the unified execution plan.

## Change control

Governance/code changes use a named branch and pull request. The product integrity workflow must pass before merge. Deletions, replacements and moves must preserve product identity and version history. Changes to this charter or release policy require a clear reason.

## Definition of done

Every product file is registered; every release has a traceable applicable authorization reference; every publication record refers to a known product; automated integrity checks pass; and no production-only or private material is introduced.
