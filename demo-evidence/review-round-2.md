CHANGES_REQUIRED

# Independent Review: Recheck (SYNTHETIC session)

Both revisions fix most first-round items, and all arithmetic recomputes correctly. Two cross-draft conflicts and two mechanical-trigger gaps still block a single releasable memo. No final memos were supplied, so the mixed-model comparison and confound disclosure remain deferred.

## Recomputation (tape.csv)

| | High | Low | Width | Last − open |
|---|---|---|---|---|
| NQ | 21155.00 @ 04:45 | 21070.00 @ 02:00 | 85.00 | +40.00 |
| ES | 6012.00 @ 04:45 | 5992.00 @ 02:00 | 20.00 | +9.00 |

Both drafts match these figures.

**Sequences:**
- **Risk, 00:00 reference:** the rows support it. NQ went 21085 → 21070 → 21120, and ES went 5995 → 5992 → 6004.
- **Research, open reference:** the rows support it. Both contracts traded below the open at 00:00 and 02:00 and back above it at 03:30.
- **Upside (22:30 → 04:45 → 05:15 → 06:00):** both drafts state it correctly.

**Sizing:** every figure verifies:
- Research: $215 → 1, $120 → 2 ($240), $172.50 → 1, $135 → 1.
- Research cap check: $35 → 0. Zero-size check: 20.00 pts → $410 → 0.
- Risk: $150 → 1, $160 → 1, $120 → 2, $135 → 1.
- All stated stops and entries sit on the 0.25 grid.

## Requested improvements, verified against the revised Risk note

| Round-1 item | Status |
|---|---|
| $80 example | **Verified.** $500 − $420 − $0 = $80, and min($250, $80) = $80. All four floors equal 0, and the note says to skip them. |
| Stop vs. invalidation | **Verified.** Invalidation is now "a trade at or below the stop" (inclusive). |
| Sized shorts | **Verified** (entries, stops and sizes). Trigger is not yet mechanical (open item 3). |
| Two-decimal prices | Verified in the scenario table. Width and change cells show 85 / +40. Minor: use 85.00 / +40.00. |
| Independence, blackout endpoints, banner and footer, upside observation | **Verified.** |

## Open issues

1. **[Research + Risk] Level sets still conflict.**
   - NQ long: Research 21140.00 / 21129.75 ($215) vs. Risk 21132.00 / 21125.00 ($150).
   - ES long: 6009.00 / 6005.75 ($172.50) vs. 6009.00 / 6006.00 ($160).
   - The bullish triggers are also incompatible. Research requires *no* trade ≤ 21129.75 (hold). Risk requires a pullback *below* 21130.00.
   - **Required:** adopt one set. Make every sizing example, the cap check and the $80 case use that set's entry and stop. The $80 result stays 0 under either set.

2. **[Research + Risk] Sweep reference is still split.** Research uses the 21:00 open, and Risk uses the 00:00 print. Both are tape-supported. **Required:** pick one for the final memo.

3. **[Risk] The bearish trigger is not mechanical.** "Break below 21125.00, a retest of that level" does not define either term. **Required:** define both by prints. For example:
   - Break: a trade ≤ 21124.75.
   - Retest: a later trade at 21125.00 with no trade ≥ 21130.25.
   - Apply the same structure to ES.

   Also state whether a print at the stop *before* entry cancels the setup. Example: the bullish pullback reaches 21125.00 before 21132.00 trades.

4. **[Research] The short-condition window is unbounded.** "No trade ≥ 21130.25 before entry" (NQ) and "≥ 6008.25" (ES) are already violated by the 06:00 prints (21140.00, 6009.00) if read from session start. Read literally, the shorts can never trigger. **Required:** start the window at the trigger print. For example: "after the first trade ≤ 21124.75 at or after 06:36."

5. **[Research] The ES long stop collides with the ES short entry.** The ES long stop (6005.75) equals the ES short entry. The draft flags this but does not resolve it. **Required:** state that a long's stop-out print does not count as the short's entry unless the short's own conditions are met. Otherwise, move one level by a tick and re-size.

6. **[Research + Risk] Word count is unconfirmed.** Research reports about 520 words. My estimate, counting table text, is roughly 600–700. Risk is about 480. **Required:** the merged memo must carry an actual count of 600 words or fewer.

7. **[Risk] Minor.** The limitations list omits "anything after 06:00, including the reaction to the 06:30 event." Either add it or defer to Research §5 in the merged memo.

**To approve:** I need items 1–6 resolved in a single merged memo, then a recheck of its levels, sizing, $80 case and word count.
