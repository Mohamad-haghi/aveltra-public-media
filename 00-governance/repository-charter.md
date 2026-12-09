# AVELTRA Public Media — Repository Charter

## Mission

Maintain one authoritative, public-facing library of AVELTRA media products that have passed quality review and have explicit permission for public release.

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

The private production workspace creates and reviews content. This repository receives only the approved public-release output. Publication tools consume released assets or separately supplied approved attachments. The destination platform's publication state is recorded here only after it is confirmed.

This repository does not own production workflows, client work, marketing strategy or research.

## Record ownership

- `01-products/registry.csv` is the authoritative index of released product files.
- `02-publication-records/publications.csv` is the authoritative log of actual channel publications.
- Governance documents define the rules; operational notes must not silently override them.

## Change control

All changes must use a named branch and a pull request. The product integrity workflow must pass before merge. Deletions, replacements and moves must preserve the correct product identity and version history. Changes to the charter or release policy require a clear reason in the pull request.

## Definition of done

The repository is healthy when every product file is registered, every release has a traceable approval reference, every publication record refers to a known product, automated checks pass, and no production-only or private material is introduced.
