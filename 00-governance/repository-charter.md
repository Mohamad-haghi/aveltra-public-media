# AVELTRA Public Media — Repository Charter

## Mission

Maintain one authoritative, public-facing library of AVELTRA media products that have passed the applicable quality checks and are covered by either a product-specific approval or the owner's standing Public Media transfer authorization.

## Responsibilities

1. Store final public-release files.
2. Maintain a product registry that identifies each product, its version, files, approval reference and known provenance.
3. Maintain a separate record of actual publications on external channels.
4. Enforce the repository boundary through automated validation and human review.

## Outside this repository

The following belong in the private production workspace or another designated repository:

- Editable/source projects, raw exports and working files.
- Prompts, generation recipes, templates and automation code.
- Drafts, rejected variants and unapproved content.
- Internal research, client-private information and credentials.
- Operational publishing procedures and technical test fixtures; these are maintained in the relevant private repository, with cross-repository procedures owned by Shared Foundation.

The former temporary migration-hold area has been retired. It is not an exception to this repository boundary.

## Relationship to other AVELTRA workspaces

The private production workspace creates and reviews content. For Instagram Feed single-image assets, the owner's upload to the private inbox is the per-image approval signal; after automated QC, standing owner authorization permits transfer here without another approval. Other media types retain their existing product-specific release approval until migrated. Publication tools consume released assets or separately supplied approved attachments. The destination platform's publication state is recorded here only after it is confirmed. No repository transfer authorizes social-channel scheduling or publication.

This repository does not own production workflows, client work, marketing strategy or research.

## Record ownership

- `01-products/registry.csv` is the authoritative index of released product files.
- `02-publication-records/publications.csv` is the authoritative log of actual channel publications.
- Governance documents define the rules; operational notes must not silently override them.

## Change control

All changes must use a named branch and a pull request. The product integrity workflow must pass before merge. Deletions, replacements and moves must preserve the correct product identity and version history. Changes to the charter or release policy require a clear reason in the pull request.

## Definition of done

The repository is healthy when every product file is registered, every release has a traceable applicable authorization reference (per-product approval or standing authorization marker within its defined scope), every publication record refers to a known product, automated checks pass, and no production-only or private material is introduced.
