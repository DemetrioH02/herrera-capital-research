# Herrera Capital Research: Premarket IC Memo (Research, revision 1)
**SYNTHETIC. Fictional tape and event. $50,000 paper equity. Paper trading only. No live inference, no orders.**

## 1. Overnight metrics (21:00–06:00 PT, 8 samples)

| | NQ | ES |
|---|---|---|
| Open (21:00) | 21100.00 | 6000.00 |
| Last (06:00) | 21140.00 | 6009.00 |
| Sampled high | 21155.00 @ 04:45 | 6012.00 @ 04:45 |
| Sampled low | 21070.00 @ 02:00 | 5992.00 @ 02:00 |
| Width | 21155.00 − 21070.00 = **85.00** | 6012.00 − 5992.00 = **20.00** |
| Last − open | 21140.00 − 21100.00 = **+40.00** | 6009.00 − 6000.00 = **+9.00** |

These are sampled extrema only. The true highs and lows may have been further out.

## 2. Candidate sweep and reclaim (reference level: 21:00 open)

**Downside**
- **Observed:** Both contracts were below the open at 00:00 (21085.00 / 5995.00) and at 02:00 (21070.00 / 5992.00). Both were back above it at 03:30 (21120.00 / 6004.00).
- **Interpretation:** Sell stops below the open may have been swept, and the open was then reclaimed. This is unconfirmed because the tape has no volume or order-flow data.

**Upside**
- **Observed:** 04:45 (21155.00 / 6012.00) traded above the 22:30 print (21130.00 / 6008.00). 05:15 (21125.00 / 6006.00) fell back below it, and 06:00 (21140.00 / 6009.00) was above it again.
- **Interpretation:** Buy stops above the 22:30 print may have been run. Whether that move held or failed is unresolved.

## 3. Conditional scenarios (synthetic)

"Trade at X" means any printed trade at that price. A hold or reclaim is defined only by the trades listed in each row.

| Scenario | Trigger and condition | Entry / stop | Invalidation |
|---|---|---|---|
| NQ long | Trades 21130.00, then no trade ≤ 21129.75 (hold), then trades 21140.00 | 21140.00 / 21129.75 | Trade ≤ 21129.75 |
| NQ short | Trades 21124.75 with no trade ≥ 21130.25 (no reclaim) before entry | 21124.75 / 21130.25 | Trade ≥ 21130.25 |
| ES long | Trades 6008.00, then no trade ≤ 6005.75 (hold), then trades 6009.00 | 6009.00 / 6005.75 | Trade ≤ 6005.75 |
| ES short | Trades 6005.75 with no trade ≥ 6008.25 before entry | 6005.75 / 6008.25 | Trade ≥ 6008.25 |

For the shorts, 21100.00 / 21070.00 (NQ) and 6000.00 / 5992.00 (ES) are reference levels, not targets.

**No-trade case.** Stand aside if any of these is true:
- Neither sequence has completed (this is the definition of chop).
- The entry is stamped between 06:25 and 06:35 PT inclusive. The first eligible minute is 06:36.
- The size formula gives zero.
- The daily cap is used up.

## 4. Sizing inputs for Risk (independent examples)

Planned loss per contract = stop points × point value + $10.
Size = floor(min($250, remaining daily capacity) ÷ planned loss per contract). Size is never rounded up.

| Example | Stop pts | Loss/contract | Size | Planned risk |
|---|---|---|---|---|
| NQ long | 10.25 | 10.25 × 20 + 10 = $215.00 | floor(250 ÷ 215) = 1 | $215.00 |
| NQ short | 5.50 | 5.50 × 20 + 10 = $120.00 | floor(250 ÷ 120) = **2** | $240.00 |
| ES long | 3.25 | 3.25 × 50 + 10 = $172.50 | floor(250 ÷ 172.50) = 1 | $172.50 |
| ES short | 2.50 | 2.50 × 50 + 10 = $135.00 | floor(250 ÷ 135) = 1 | $135.00 |

- **Cap check:** $500 − $250 realized − $215 open NQ risk = $35 remaining. ES long: floor(35 ÷ 172.50) = 0, so no entry.
- **Zero-size check:** This uses a hypothetical wide NQ long stop at the 03:30 print, 21120.00, which is not a scenario level. 20.00 × 20 + 10 = $410, and floor(250 ÷ 410) = 0, so no trade.
- **Independence:** The NQ and ES examples cannot both be assumed entered at full size. Recalculate capacity after any entry.
- **Slippage:** Gaps or slippage can make the actual loss larger than the planned risk.

## 5. What the tape cannot establish
- Extremes and price paths between samples, and the order of moves within each interval.
- Volume, order flow, resting stops or intent. The "sweep" is only an inference.
- Spreads, liquidity, or whether any fill at these prices could have been executed.
- Anything after 06:00, including how price reacts to the 06:30 event.

## 6. Decision checklist
- [ ] Is the memo labeled SYNTHETIC, paper only, no orders?
- [ ] Has the trigger and condition printed, with entry outside 06:25–06:35 PT?
- [ ] Is the stop on a 0.25 increment and at the stated invalidation?
- [ ] Is size at least 1, without rounding up?
- [ ] Do realized losses plus open planned risk stay at or under $500?

If any answer is no, don't trade.

*All prices, times and events are fictional.*

---

**Changes made (Research feedback items 1–6):**
1. **Length:** I cut the prose, used one observed and one interpretation bullet per side, and reduced the checklist to 5 items. The memo is now about 520 words.
2. **Bearish sizing:** I added NQ short (2 contracts, $240) and ES short (1 contract, $135) as the reviewer specified.
3. **Definitions:** "Hold" and "reclaim" are now trade-based rules, and chop means neither sequence has completed.
4. **Zero-size example:** It now uses 21120.00, labeled as a hypothetical wide stop, so it no longer collides with the 21124.75 short entry.
5. **Sweep reference:** I adopted the 21:00 open and propose it, along with the Research level set, for the cross-draft reconciliation with Risk.
6. **Controls:** I added the $50,000 paper equity and the "no live inference, no orders" banner.

All metrics, timestamps and long-sizing figures are unchanged, since the review verified them. The $80 example and Risk's stop convention are Risk-role items and are not addressed here. One thing to watch: the ES long invalidation (6005.75) is the same price as the ES short trigger.
