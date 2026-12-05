# Independent Review: First Pass (SYNTHETIC session)

**Status: both drafts returned for corrections.** This is the first review. A recheck will follow once the revised Risk note arrives.

## Independent recomputation (tape.csv)

| | Open 21:00 | High | Low | Width | Last 06:00 | Last − open |
|---|---|---|---|---|---|---|
| NQ | 21100.00 | 21155.00 @ 04:45 | 21070.00 @ 02:00 | 85.00 | 21140.00 | **+40.00** |
| ES | 6000.00 | 6012.00 @ 04:45 | 5992.00 @ 02:00 | 20.00 | 6009.00 | **+9.00** |

- **Extrema:** Both drafts match these figures.
- **Downside sequence:** The tape rows bear it out. 00:00 and 02:00 are below the open, and 03:30 (21120 / 6004) is back above both the open and the 00:00 print.
- **Upside sequence:** The tape rows bear it out. 04:45 is above the 22:30 print (21130 / 6008), 05:15 is below it (21125 / 6006), and 06:00 is above it again (21140 / 6009).

My sizing recomputations all match the drafts:
- R-NQ long: 10.25 pts → $215 → 1 contract
- R-ES long: 3.25 pts → $172.50 → 1 contract
- R cap check: $35 left → 0 contracts
- R zero-size: 15.25 pts → $315 → 0 contracts
- K-NQ: 7.00 pts → $150 → 1 contract
- K-ES: 3.00 pts → $160 → 1 contract
- K stressed: $75 left → 0 contracts for both

---

## Research

**What passes:** the extrema and timestamps, the split between observation and interpretation (§2), the limitations (§5), the inclusive blackout, and the flooring rules.

1. **Length (fails the 600-word rule).** My estimate puts the draft at about 750–800 words on its own. The combined memo must be 600 words or fewer. Cut the §1 prose, shorten §2 to one observed bullet and one interpretation bullet per side, and fold §6 into about 5 items.
2. **Bearish scenarios are not sized.** §3 NQ/ES bearish give a trigger and an invalidation but no entry or stop, so the scenario levels and sizing inputs don't line up. Add these as the substantive improvement:
   - **NQ short:** entry 21124.75, stop 21130.25. That is 5.50 pts × $20 + $10 = $120 per contract. floor(250 ÷ 120) = **2 contracts**, so **$240** planned. This is the only case where the floor yields more than 1, so it is worth showing.
   - **ES short:** entry 6005.75, stop 6008.25. That is 2.50 × $50 + $10 = $135 per contract. floor(250 ÷ 135) = **1 contract**, so **$135** planned.
3. **"Holds" and "chopping" are undefined.** In §3 NQ bullish ("retests 21130.00, holds") and in the no-trade bullet, state the rules mechanically. For example: hold means no trade at or below 21129.75 after touching 21130.00. Chop means neither trigger has printed.
4. **The zero-size example reuses the bearish trigger.** In §4, a stop at 21124.75 is the short-entry level from §3. Either relabel it plainly as a hypothetical wide stop or pick a level that doesn't collide.
5. **Sweep reference.** §2 measures the sweep from the open (21100 / 6000). Risk measures it from the 00:00 print. Agree on one for the final memo.
6. Add the **$50,000 paper equity** and an explicit "no live inference, no orders" line, as the controls require.

## Risk

**What passes:** the extrema with arithmetic shown, both long-sizing examples, the stressed-capacity math, the inclusive blackout in the checklist, and the gap/slippage caveat.

1. **Required: add the $80 remaining-budget example.** Use these inputs:
   - Realized losses $250 + $170 = $420. Open planned risk $0.
   - Remaining capacity = $500 − $420 − $0 = **$80**. Available = min($250, $80) = **$80**.
   - NQ long: floor(80 ÷ 150) = **0**. Skip.
   - ES long: floor(80 ÷ 160) = **0**. Skip.
   - If Research's shorts are adopted, also show NQ short floor(80 ÷ 120) = **0** and ES short floor(80 ÷ 135) = **0**.
   - State that size is never rounded up. This example can replace the $75 case to save words.
2. **Stops sit on the invalidation level, not beyond it.** "Long at 21,132, invalidate at 21,125 (05:15)" uses 21125 as both the stop and the start of the bearish break. Define invalidation as "a trade at or below 21125.00", or move the stop one tick beyond it and re-size: 21124.75 gives 7.25 pts → $155 → 1 contract. Apply the same fix to ES at 6006 (5.75 gives 3.25 pts → $172.50 → 1 contract).
3. **Bearish rows have no entry, stop, or size.** "Short toward 21,070, invalidate on a reclaim of 21,125" does not define a reclaim, gives no stop, and the 02:00 low is a reference level, not a target. Specify tick-aligned entries and stops (see Research item 2) and size them.
4. **Tick alignment is implicit.** Write prices to two decimals (21132.00, 6006.00) so the 0.25-point grid can be checked.
5. **Independent examples.** Add one sentence: the NQ and ES examples cannot both be assumed entered at full size, and capacity must be recalculated after the first entry.
6. **Blackout endpoints.** State that entries stamped 06:25 and 06:35 are both blocked, and that the first eligible minute is 06:36 under a minute-stamp convention.
7. **Synthetic labeling.** Add a "SYNTHETIC · paper only · no orders · no live inference" banner and footer. The table and scenarios currently carry no label.
8. **Missing reasoning for the levels.** The scenarios use the 22:30 and 05:15 prints, but the draft never describes the 04:45 run above 22:30 and the 05:15 failure. Add one observed line for that sequence, or cite Research §2.

## Cross-draft reconciliation (for the final memo)

The two drafts use conflicting levels:
- **Research:** NQ long 21140.00 / 21129.75
- **Risk:** NQ long 21132 / 21125

Choose one set. Every sizing example must use the scenario's own entry and stop.

Not applicable this round: no final memos were supplied, so the mixed-model comparison and confound disclosure are deferred.

**For the recheck:** I'll verify the $80 example, the bearish sizing, the stop/invalidation convention, the labels, and the word count against the revised Risk note. Each open item will be tagged Research or Risk.
