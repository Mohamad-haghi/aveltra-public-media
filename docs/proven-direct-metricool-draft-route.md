# AVELTRA — Proven Direct-to-Metricool Draft Route

Status: **PROVEN ON 2026-12-04**  
Scope: transfer a media file from the ChatGPT working/file-attachment context into the connected Metricool brand as a **draft**. This is a draft-ingestion route, not a public-publishing authorization.

## End-to-end flow

1. Produce/select the final media asset and perform human quality review.
2. Make the asset available to Metricool as a ChatGPT file-picker attachment. The connector input is `mediaFiles`; it resolves each attachment to a download URL and appends it to the post's media list.
3. Read Metricool `getBrandSettings`; never assume brand ID/timezone. Verified for this run: brand `Aveltra`, ID `8511162`, Instagram `aveltraco`, timezone `Asia/Tehran`.
4. Prepare the Metricool payload:
   - `blogId`: `8511162`
   - `date`: `2026-12-05T12:00:00+03:30`
   - `info`: JSON containing `draft:true`, `autoPublish:false`, `media:[]`, `providers:[{"network":"instagram"}]`, `publicationDate:{"dateTime":"2026-12-05T12:00:00","timezone":"Asia/Tehran"}`, `instagramData:{"type":"STORY","isAiGenerated":true}`, and `networkData:{}`.
   - `mediaFiles`: the actual ChatGPT file attachment.
5. Call Metricool `createScheduledPost`.
6. Record the returned draft UUID/ID/state and Planner URL.
7. Verify the draft in Metricool Planner and/or query scheduled items for a date range covering the target date. Confirm media, network/type, draft status and publication settings.
8. Keep human approval as a separate gate. Do not turn on automatic publishing without separate explicit approval.

## Proven test record — 2026-12-04

| Field | Verified value |
|---|---|
| Operation | `createScheduledPost` |
| Brand / ID | Aveltra / `8511162` |
| Network / type | Instagram / Story |
| Media mechanism | `mediaFiles` (ChatGPT attachment route) |
| Draft UUID | `3713934909684928280` |
| Metricool post/reference ID | `453817985` |
| Returned state | `PENDING` |
| `draft` | `true` |
| `autoPublish` | `false` |
| Target time | 2026-12-05 12:00 |
| Timezone | `Asia/Tehran` |
| Planner URL | https://app.metricool.com/planner/calendar?blogId=8511162&openWithPostUuid=3713934909684928280 |
| Publicly published | **No — created as a draft** |

The test used `aveltra-bridge-test.jpg` through `mediaFiles`. A copy is preserved at `test-evidence/aveltra-bridge-test.jpg`. This is a technical fixture, not an approved campaign asset.

## Important implementation details

- `media` expects public media URLs. `mediaFiles` is the tested ChatGPT attachment mechanism; the connector resolves attachments and appends their download URLs before submitting to Metricool.
- Do not assume arbitrary local paths work. A path is usable only if the calling client exposes it as an accepted attachment reference.
- Instagram Stories accept image or video. Set `instagramData.type:"STORY"`. A Story has no caption of its own; when Story is the only network, do not send a text caption.
- Instagram Reels require video and `instagramData.type:"REEL"`; do not reuse Story type.
- Set `instagramData.isAiGenerated:true` when content is AI-generated or significantly altered by AI.
- Use the timezone from `getBrandSettings`, not device timezone.
- For review-only staging, set both `draft:true` and `autoPublish:false`. The latter alone does not mean a draft.
- Creating a draft is allowed in this workflow. Approval, automatic scheduling, and public publication require a separate explicit instruction.
- Confirm the Planner URL opens the intended draft. If a listing endpoint omits drafts, report that limitation rather than claiming listing verification.

## Repeatable checklist

- [ ] Final media reviewed (visual quality, dimensions, Persian text, audio/video checks).
- [ ] Brand and timezone fetched from Metricool.
- [ ] Correct network and content type selected.
- [ ] Intended file attached through `mediaFiles`.
- [ ] `draft:true` and `autoPublish:false` explicitly set.
- [ ] Correct date/time and timezone supplied.
- [ ] AI declaration set when applicable.
- [ ] Metricool UUID, ID, state and Planner URL recorded.
- [ ] Draft reopened/verified in Planner.
- [ ] No public publication without separate approval.

## What this proof does not establish

This proves an available ChatGPT file attachment can be ingested by Metricool and staged as an Instagram Story draft. It does not yet prove every fresh ImageGen output is automatically exposed as a `mediaFiles` attachment without user intervention, nor that Reels, feed carousels and multi-frame Stories behave identically. Test those separately.

## Related route

The alternative GitHub public-media URL route is documented in `docs/github-public-media-to-metricool.md`. It is a separate experiment and must not be conflated with the proven ChatGPT-attachment route.
