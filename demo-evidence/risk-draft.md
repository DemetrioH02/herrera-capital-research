# Herrera Capital Research | Synthetic Premarket Committee Memo

**Fictional paper session · 21:00–06:00 PT**

| Contract | Open · 21:00 | Sampled high · 04:45 | Sampled low · 02:00 | Width | Last · 06:00 | Last minus open |
|---|---:|---:|---:|---:|---:|---:|
| NQ | 21,100.00 | 21,155.00 | 21,070.00 | 21,155 − 21,070 = **85.00 pts** | 21,140.00 | 21,140 − 21,100 = **+40.00 pts** |
| ES | 6,000.00 | 6,012.00 | 5,992.00 | 6,012 − 5,992 = **20.00 pts** | 6,009.00 | 6,009 − 6,000 = **+9.00 pts** |

**Possible downside liquidity sweep.** At 02:00 PT, NQ fell to 21,070 and ES to 5,992, below their 00:00 prints of 21,085 and 5,995. At 03:30, both were back above those earlier levels, at 21,120 and 6,004. The sampled break and recovery are consistent with a liquidity sweep. The tape cannot establish whether stops triggered, how much liquidity traded, the price path between samples, true session extrema, or executable fills.

## Conditional paper scenarios

| Contract | Bullish | Bearish | No trade |
|---|---|---|---|
| NQ | After a pullback, a reclaim of 21,130 (22:30) supports a hypothetical long at 21,132. Invalidate at 21,125 (05:15). | A break below 21,125 followed by a failed reclaim supports a short toward 21,070. Invalidate on a reclaim of 21,125. | Price stays between 21,125 and 21,130 without either trigger. |
| ES | After a pullback, a reclaim of 6,008 (22:30) supports a hypothetical long at 6,009. Invalidate at 6,006 (05:15). | A break below 6,006 followed by a failed reclaim supports a short toward 5,992. Invalidate on a reclaim of 6,006. | Price stays between 6,006 and 6,008 without either trigger. |

## Synthetic risk sizing

Paper equity is **$50,000**. The per-trade cap is **$250** and the daily planned loss cap is **$500**. Remaining daily capacity equals $500 minus realized losses and open planned risk. Available risk is the lesser of $250 and that remaining capacity.

| Independent example | Entry and stop | Planned loss per contract | Capacity and available risk | Floored size and total |
|---|---|---|---|---|
| NQ long | 21,132 → 21,125, **7.00 pts** | 7 × $20/pt + $10 = **$150** | $500 − $0 realized − $0 open = $500. Available **$250**. | floor($250 ÷ $150) = **1**, totaling **$150** |
| ES long | 6,009 → 6,006, **3.00 pts** | 3 × $50/pt + $10 = **$160** | $500 − $0 realized − $0 open = $500. Available **$250**. | floor($250 ÷ $160) = **1**, totaling **$160** |

**Stressed capacity.** With $400 in realized losses and $25 in open planned risk, remaining capacity is $500 − $400 − $25 = **$75**. Available risk is $75, so both examples floor to **zero contracts**. Skip both. Gaps or slippage can push actual losses above planned risk.

## Decision checklist

- Confirm the trigger and invalidation. Use 0.25-point increments.
- Block new entries **06:25 through 06:35 PT inclusive** around the fictional 06:30 PT event.
- Recalculate capacity before each entry, including any second entry, using realized losses and existing open planned risk. Floor size and skip if zero.
- Keep the exercise on paper.
