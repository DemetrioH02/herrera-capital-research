# Herrera Capital Research | Premarket Committee Memo

**SYNTHETIC · paper only · no orders · no live inference**  
Fictional overnight session, 21:00–06:00 PT. All timestamps are Pacific.

| Contract | Open 21:00 | Sampled high 04:45 | Sampled low 02:00 | Width (pts) | Last 06:00 | Last − open (pts) |
|---|---:|---:|---:|---:|---:|---:|
| NQ | 21,100.00 | 21,155.00 | 21,070.00 | 21,155 − 21,070 = **85** | 21,140.00 | 21,140 − 21,100 = **+40** |
| ES | 6,000.00 | 6,012.00 | 5,992.00 | 6,012 − 5,992 = **20** | 6,009.00 | 6,009 − 6,000 = **+9** |

**Observed.** Both contracts broke below their 00:00 prints (NQ 21,085.00, ES 5,995.00) at 02:00 and recovered above them at 03:30 (21,120.00 and 6,004.00). Both exceeded their 22:30 prints at 04:45, fell below them at 05:15, and regained them at 06:00.

**Interpretation.** The break and recovery around the 00:00 prints are consistent with a downside liquidity sweep. The samples cannot establish stop activation, traded liquidity, the path between prints, true extrema, or executable fills.

## Synthetic scenarios and sizing

- **Bullish.** After a pullback below the 22:30 reference (NQ 21,130.00, ES 6,008.00), require a trade back above it, then a trade at the listed entry. Invalidate on a trade at or below the stop.
- **Bearish.** Require a break below the 05:15 reference (NQ 21,125.00, ES 6,006.00), a retest of that level, then a trade back down to the listed entry. Invalidate on a trade at or above the stop. The 02:00 lows are reference levels.
- **No trade** if neither trigger sequence prints, the blackout applies, or size floors to zero.

On **$50,000 paper equity**, each example independently starts with $0 realized losses and $0 open planned risk. Daily capacity is $500 − $0 − $0 = **$500**. Available risk is min($250 per-trade cap, $500) = **$250**. All entries and stops align to the **0.25-point** tick grid.

| Scenario | Entry → stop | Distance | Planned loss per contract | Floored size and total |
|---|---|---:|---:|---:|
| NQ long | 21,132.00 → 21,125.00 | 7.00 pts | 7 × $20 + $10 = $150 | floor(250/150) = **1** ($150) |
| ES long | 6,009.00 → 6,006.00 | 3.00 pts | 3 × $50 + $10 = $160 | floor(250/160) = **1** ($160) |
| NQ short | 21,124.75 → 21,130.25 | 5.50 pts | 5.50 × $20 + $10 = $120 | floor(250/120) = **2** ($240) |
| ES short | 6,005.75 → 6,008.25 | 2.50 pts | 2.50 × $50 + $10 = $135 | floor(250/135) = **1** ($135) |

Each calculation includes a fictional $10 allowance per contract. Gaps or slippage can push actual losses above plan.

**Stress case.** Realized losses of $250 + $170 = $420 and $0 open planned risk leave $500 − $420 − $0 = **$80**. Available risk is min($250, $80) = **$80**. NQ long floor(80/150), ES long floor(80/160), NQ short floor(80/120), and ES short floor(80/135) each equal **0**. Skip all four.

*Revision changes.* Replaced the $75 stress case with $80, retained the Risk long levels with inclusive invalidation, and added sized shorts, mechanical triggers, tick checks, and explicit blackout endpoints.

## Decision checklist

- Verify the trigger and tick-aligned stop.
- Block new entries from **06:25 through 06:35 inclusive** around the fictional **06:30** event. Both endpoint stamps are blocked. **06:36** is the first eligible minute under minute stamping.
- Recalculate capacity after the first entry before assuming both contracts can be traded at full size. Always floor size, never round up, and skip zero.

**SYNTHETIC · paper only · no orders · no live inference**
