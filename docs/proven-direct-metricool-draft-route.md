# AVELTRA — Proven direct ChatGPT attachment → Metricool draft route

**Status:** Proven on 2026-12-04.  
**Purpose:** Transfer an available ChatGPT file attachment to the connected Metricool brand and stage it as a review-only Instagram draft.

## End-to-end procedure

1. Produce/select the final asset and complete human QA (visual quality, dimensions, Persian text, audio/video checks).
2. Make the asset available as a ChatGPT file-picker attachment. Use Metricool `createScheduledPost` input `mediaFiles`. This connector resolves each attachment to a download URL and appends it to the media list.
3. Fetch `getBrandSettings` before each production run. Verified for the proof: brand `Aveltra`, ID `8511162`, Instagram `aveltraco`, timezone `Asia/Tehran`.
4. Prepare payload:
   - `blogId: "8511162"`
   - `date: "2026-12-05T12:00:00+03:30"`
   - `mediaFiles: [<actual ChatGPT attachment>]`
   - `info` JSON: `draft:true`, `autoPublish:false`, `media:[]`, `providers:[{"network":"instagram"}]`, `publicationDate:{"dateTime":"2026-12-05T12:00:00","timezone":"Asia/Tehran"}`, `instagramData:{"type":"STORY","isAiGenerated":true}`, `networkData:{}`.
5. Call `createScheduledPost`.
6. Record Metricool post ID, UUID, returned state and Planner URL.
7. Verify the draft in Planner and/or with `getScheduledPosts` over a range covering its date. Confirm media, network/type, draft and auto-publish flags.
8. Keep human approval separate. Never turn on automatic publishing or publish publicly without a separate explicit instruction.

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

The test used `aveltra-bridge-test.jpg`. It is a technical test fixture, not an approved campaign creative.

## Important implementation notes

- `media` is for public URLs; `mediaFiles` is the tested ChatGPT attachment bridge.
- Do not assume arbitrary local filesystem paths are valid attachment references. Confirm the file is actually exposed to the connector.
- Instagram Story accepts image or video. Set `instagramData.type:"STORY"`. Story has no caption of its own; when it is the only network, omit text.
- Reels require video and `instagramData.type:"REEL"`; test them separately.
- Set `instagramData.isAiGenerated:true` when content is AI-generated or significantly altered by AI.
- Always use the timezone from `getBrandSettings`.
- For review staging, explicitly set both `draft:true` and `autoPublish:false`.
- A draft being created does not mean the post is published or approved.

## Repeat checklist

- [ ] Final media reviewed.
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

Proves that an available ChatGPT attachment can be ingested and staged as an Instagram Story draft. It does not yet prove that every fresh ImageGen output is automatically exposed as an attachment, or that Reel MP4s, feed carousels and multi-frame Stories work identically. These need separate tests.

The separate GitHub Raw URL route is documented in [github-public-media-to-metricool.md](github-public-media-to-metricool.md).
