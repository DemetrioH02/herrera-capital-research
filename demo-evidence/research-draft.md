# Herrera Capital Research: Premarket IC Memo (first draft)
**SYNTHETIC. Fictional tape, fictional event, paper trading only. No live conditions, no orders.**

## 1. Overnight metrics (21:00–06:00 PT, sampled)

| Metric | NQ | ES |
|---|---|---|
| Open (21:00) | 21100.00 | 6000.00 |
| Last (06:00) | 21140.00 | 6009.00 |
| Sampled high | 21155.00 @ 04:45 | 6012.00 @ 04:45 |
| Sampled low | 21070.00 @ 02:00 | 5992.00 @ 02:00 |
| Width | 85.00 pts | 20.00 pts |
| Last − open | **+40.00** | **+9.00** |

The highs and lows are the highest and lowest of the 8 samples. The true extremes may have gone further.

## 2. Candidate sweep and reclaim

**What the tape shows:**
- **Downside:** Both contracts opened at 21100.00 / 6000.00 (21:00). They printed below the open at 00:00 (21085.00 / 5995.00) and again at 02:00 (21070.00 / 5992.00). By 03:30 they were back above the open (21120.00 / 6004.00).
- **Upside:** The 22:30 sample (21130.00 / 6008.00) was the high before 04:45. At 04:45 both printed above it (21155.00 / 6012.00). At 05:15 both were back below it (21125.00 / 6006.00). At 06:00 both were above it again (21140.00 / 6009.00).

**Interpretation (a hypothesis, not proven):** Sell stops below the open may have been swept between 00:00 and 02:00, and the 03:30 sample shows the open reclaimed. The 04:45 print may have run buy stops above 21130.00 / 6008.00. Whether that move failed or held is unclear, because 05:15 and 06:00 point in opposite directions. The tape contains no volume or order-flow data that would confirm either sweep.

## 3. Conditional scenarios (synthetic)

**NQ bullish:** Price retests 21130.00, holds and trades back to 21140.00. *Hypothetical entry 21140.00, stop 21129.75.* Invalidation: a trade at or below 21129.75.

**NQ bearish:** Price trades at or below 21124.75 (below the 05:15 sample) and does not reclaim 21130.00. Reference levels are 21100.00 and 21070.00. Invalidation: a trade at or above 21130.25.

**ES bullish:** Price holds above 6008.00 and trades at 6009.00. *Hypothetical entry 6009.00, stop 6005.75.* Invalidation: a trade at or below 6005.75.

**ES bearish:** Price trades at or below 6005.75 and does not reclaim 6008.00. Reference levels are 6000.00 and 5992.00. Invalidation: a trade at or above 6008.25.

**No-trade case:** Stand aside if any of these is true:
- Price is chopping between 21125.00 and 21130.00 (NQ) or 6006.00 and 6008.00 (ES).
- The entry time falls between 06:25 and 06:35 PT inclusive (event blackout).
- The size formula gives zero.
- The daily cap is used up.

## 4. Risk sizing (worked examples, independent of each other)

Planned loss per contract = stop distance × point value + $10. Size = floor(available budget ÷ loss per contract). Available budget is the lesser of $250 and the remaining daily capacity.

- **NQ:** Stop distance is 10.25 pts. 10.25 × $20 = $205.00, plus $10 = **$215.00 per contract**. With a fresh day the budget is $250, so floor(250 ÷ 215) = **1 contract**, with $215 planned risk.
- **ES:** Stop distance is 3.25 pts. 3.25 × $50 = $162.50, plus $10 = **$172.50 per contract**. floor(250 ÷ 172.50) = **1 contract**, with $172.50 planned risk.
- **Daily cap check:** Suppose one $250 loss has been realized and $215 of NQ risk is still open. Remaining capacity is $500 − $250 − $215 = $35. floor(35 ÷ 172.50) = 0, so **no ES entry**.
- **Zero-size check:** A wider NQ stop at 21124.75 means 15.25 pts. 15.25 × $20 + $10 = $315, and floor(250 ÷ 315) = 0, so **no trade**. Size is never rounded up.

Gaps or slippage can make the actual loss larger than the planned risk.

## 5. What the tape cannot establish
- Extremes and price paths between samples, including whether the true highs or lows were beyond the sampled ones.
- The order of moves within each interval.
- Volume, order flow, resting stops or anyone's intent, so the "sweep" is only an inference.
- Spreads, liquidity, or whether any fill at these prices could actually have been executed.
- Anything after 06:00, including how price reacts to the 06:30 event.

## 6. Decision checklist
- [ ] Is the session labeled SYNTHETIC?
- [ ] Is the entry time outside 06:25–06:35 PT?
- [ ] Has the trigger and the reclaim or failure condition actually printed?
- [ ] Is the stop on a 0.25 increment and beyond the invalidation level?
- [ ] Is the per-contract loss (including the $10 allowance) at or under the available budget?
- [ ] Is size at least 1, without rounding up?
- [ ] Do realized losses plus open risk stay at or under $500?
- [ ] If any answer is no, don't trade.

*All prices, times and events are fictional.*
