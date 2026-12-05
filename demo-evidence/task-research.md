## Market research
Draft the tape analysis and price scenarios for the fictional 21:00–06:00 PT session. Use only the supplied tape and controls.

**Acceptance criteria**
- For NQ and ES, report the sampled high and low with timestamps, the width in points, and the signed 06:00 minus 21:00 change. Show the opening and final prices so the arithmetic can be checked.
- Identify at least one plausible liquidity sweep. Cite the prior reference, the move through it, and the subsequent reclaim using sampled prices and PT timestamps. Separate the observed price sequence from the interpretation that liquidity may have been swept.
- Give each contract a conditional bullish scenario and a conditional bearish scenario, each with a price trigger, a reclaim or failure condition, and an explicit invalidation level. Supply one no-trade case. Keep levels on 0.25-point increments and provide a hypothetical entry and stop for one scenario per contract as inputs to Risk.
- State what the tape cannot establish, including intrainterval extrema and price paths, order flow or intent, and executable fills. Label the session and scenarios synthetic. Keep the draft concise for a final memo of at most 600 words.
