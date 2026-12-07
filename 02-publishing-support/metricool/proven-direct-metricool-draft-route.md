# AVELTRA — Proven direct ChatGPT attachment → Metricool draft route

**Status:** Proven on 2026-12-04.  
**Purpose:** Transfer an available ChatGPT file attachment to the connected Metricool brand and stage it as a review-only Instagram draft.

## End-to-end procedure

1. Produce/select the final asset in the private production workspace.
2. Complete human QA: visual quality, dimensions, Persian text, audio/video checks and public-release clearance.
3. Register the final public asset in `01-approved-media/registry.csv` before using the public-media route. The direct attachment route may be used for a private draft, but it does not bypass approval before public exposure.
4. Make the file available as a ChatGPT file-picker attachment. Use Metricool `createScheduledPost` input `mediaFiles`.
5. Fetch `getBrandSettings` before each production run and verify brand, network and timezone.
6. Prepare payload with `draft:true`, `autoPublish:false`, the actual attachment in `mediaFiles`, and the correct network/content type.
7. Call `createScheduledPost`.
8. Record Metricool post ID, UUID, returned state and Planner URL.
9. Verify the draft in Planner and/or with `getScheduledPosts`. Confirm media, network/type, draft and auto-publish flags.
10. Keep human approval separate. Never publish publicly or enable automatic publishing without a separate explicit instruction.

## Successful proof record — 2026-12-04

| Field | Value |
|---|---|
| Operation | `createScheduledPost` |
| Brand / ID | Aveltra / `8511162` |
| Network / type | Instagram / Story |
| Input | `mediaFiles` (ChatGPT attachment) |
| Post ID | `453817985` |
| Draft UUID | `3713934909684928280` |
| Provider state | `PENDING` |
| Draft | `true` |
| Auto publish | `false` |
| Scheduled time | 2026-12-05 12:00 |
| Timezone | `Asia/Tehran` |
| Planner | https://app.metricool.com/planner/calendar?blogId=8511162&openWithPostUuid=3713934909684928280 |
| Published publicly | **No — draft only** |

The test used `aveltra-bridge-test.jpg`, a technical fixture rather than approved campaign creative.

## Important implementation notes

- `media` is for public URLs; `mediaFiles` is the tested ChatGPT attachment bridge.
- Do not assume arbitrary local filesystem paths are valid attachment references.
- Instagram Story accepts image or video. Set `instagramData.type:"STORY"`. Story has no caption of its own; when it is the only network, omit text.
- Reels require video and `instagramData.type:"REEL"`; test them separately.
- Set `instagramData.isAiGenerated:true` when content is AI-generated or significantly altered by AI.
- Always use the timezone from `getBrandSettings`.
- Explicitly set both `draft:true` and `autoPublish:false`.
- A draft being created does not mean the post is published or approved.

## Repeat checklist

- [ ] Final media reviewed.
- [ ] Public-release approval and registry status verified where applicable.
- [ ] Brand/timezone re-fetched.
- [ ] Correct network and content type.
- [ ] Actual attachment supplied in `mediaFiles`.
- [ ] `draft:true` and `autoPublish:false`.
- [ ] Correct local publication time and timezone.
- [ ] AI declaration set when applicable.
- [ ] UUID, post ID, state and Planner URL recorded.
- [ ] Draft reopened and preview checked.
- [ ] No public publication without separate approval.

## Scope of proof / limitations

Proves that an available ChatGPT attachment can be ingested and staged as an Instagram Story draft. It does not prove that every fresh ImageGen output is automatically exposed as an attachment, or that Reel MP4s, feed carousels and multi-frame Stories work identically. These need separate tests.
