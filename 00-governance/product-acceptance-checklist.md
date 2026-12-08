# Product Quality and Release Acceptance

This is a short human gate, not a production bureaucracy. Complete one review per product version before setting its registry rows to `RELEASED`.

## A. Review the final exported files

Review the exact files that will be placed in `01-products/`, not only a preview, editable project or earlier export.

- [ ] Every file opens and renders/plays correctly; no corruption, missing frames, broken fonts or export artifacts.
- [ ] Visual composition is intentional: crop, alignment, contrast, legibility, safe margins and consistency are acceptable.
- [ ] Technical format is suitable for the intended destination: dimensions, aspect ratio, resolution, file type, duration and audio are checked where relevant.
- [ ] Text is readable on a typical phone screen. No accidental spelling, punctuation, RTL/LTR or font-rendering defects.
- [ ] All assets in a carousel/story sequence are in the intended order and form one coherent sequence.

## B. Check the content

- [ ] Names, dates, numbers, prices, statistics, quotations and factual claims are accurate or supported by an evidence reference.
- [ ] The message is clear, relevant to the intended audience and does not promise results that cannot be substantiated.
- [ ] Call to action, contact details, links and account identifiers are correct, if present.
- [ ] The content does not expose private client information, personal data, credentials, private messages, account dashboards or unintended people.
- [ ] Any identifiable person, customer story, testimonial, logo, music, stock asset, font or third-party material has an appropriate permission/licence for the intended public use.
- [ ] Brand name, logo, colours, typography and tone are consistent with the approved AVELTRA identity.

## C. Record the decision

Create one row in `02-publication-records/release-approvals.csv` for the product version.

Allowed QC values are `PASS`, `FAIL` or `NA`:

| Field | PASS means |
|---|---|
| `visual_qc` | Final visual review passed |
| `technical_qc` | File integrity and destination format passed |
| `factual_qc` | Claims were checked; use NA only if there are no factual claims to verify |
| `brand_qc` | Brand and message review passed |
| `rights_qc` | Ownership, licence and permission are cleared |
| `privacy_qc` | Privacy review passed; use NA only when no personal/client information or identifiable people are present |

For an `APPROVED` record:
- Visual, technical, brand and rights checks must be `PASS`.
- Factual and privacy checks must be `PASS` or `NA` only when genuinely not applicable.
- `reviewer`, `evidence_ref` and a valid `approved_at` date/time are mandatory.
- Put a concise reason for any `NA` in `notes`.

A failed check means the product is not approved. Fix the issue, export again and repeat the review. Do not mark an asset `RELEASED` until the approval record exists and is `APPROVED`.

## D. Product-type checks

- **Image:** verify crop, legibility, resolution and that no unwanted metadata or private information is exposed.
- **Carousel:** review every slide at phone size, slide order, narrative flow, cover promise and final CTA.
- **Story:** check vertical safe zones, legibility, sequence continuity and interactive sticker/link placement if used.
- **Reel:** watch the complete exported file with sound; check opening hook, pacing, captions/subtitles, audio rights, transitions, final frame and platform-safe framing.

## E. Keep the two approvals separate

This checklist approves release into the public repository only. It does not authorize publishing to Instagram, Facebook or another channel. Social publication requires its own decision and a later entry in `publications.csv`.

## Limits of automation

The validator checks that the approval record is complete and consistent. It does not inspect visual quality, prove factual claims, identify copyrighted material, verify consent or guarantee privacy. Those remain human responsibilities.
