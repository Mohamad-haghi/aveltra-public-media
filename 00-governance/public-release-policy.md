# Public Release Policy

## Purpose and boundary

This repository is the public library of final AVELTRA media products. It is not a production workspace. Drafts, editable projects, prompts, source files, experiments, internal research, private client material and credentials belong elsewhere.

Only files intended and approved for public release belong under `01-products/`.

## Product records

Every file under `01-products/` must have exactly one row in `01-products/registry.csv`.

- `product_id` stays stable across versions.
- Each individual file has a unique `asset_id`.
- Files belonging to one product version share the same product ID, version, name, type and release approval.
- A carousel is one product version with individually registered files and contiguous slide order beginning at 1.
- Do not overwrite a released file in place. Add a new version and preserve the previous record.

New products outside the standing-authorized Instagram Feed image route use `RELEASED` and one matching approval record in `02-publication-records/release-approvals.csv`.

For the Instagram Feed single-image route only, the owner has granted standing permission to transfer an image to this public repository after the owner has reviewed it and uploaded it to the private `aveltra-media` inbox. The upload is the per-image owner action; no second public-release approval is required. Record `standing-owner-authorization-v1` as the registry `approval_ref` and use the dedicated standing-authorized release status. Do not create a fabricated per-image row in `release-approvals.csv`. This standing permission does not authorize Metricool scheduling or Instagram/Facebook publication.

Historical migrated files retain `LEGACY_RELEASED` and the marker `legacy-approved-exports`. This preserves their previous classification and does not claim a new approval.

## Publication records

A product being present in this repository does not mean it has been published on a social channel. Every Instagram/Facebook item must first be staged as a Metricool Draft. The owner must approve the actual Draft and its date/time before it can be scheduled; `autoPublish=false` remains mandatory. Record actual publications in `02-publication-records/publications.csv`, including the exact product version and publication evidence.

## Repository integrity

The automated validator protects the registry, file paths, IDs, versions, carousel sequence, release references and publication records. It does not assess visual quality, factual accuracy, rights, brand suitability or privacy; those are checked when a real product is transferred.

## Working rules

- Make changes on a named branch and review them through a pull request.
- Keep this repository focused on public-ready products and the minimum records/system needed to maintain it.
- Do not add temporary material or internal production assets.
- Do not delete or relocate retained material until its destination and retention decision are confirmed.
- Merge governance/code changes only after review. Routine image transfers covered by `standing-owner-authorization-v1` do not require a separate per-image owner approval or PR merge approval.
