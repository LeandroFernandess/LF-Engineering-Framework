# PageSpeed and web performance foundations — evaluation

Date: 2026-12-02

## Scope and evidence

Reviewed the supplied [PageSpeed research](../reference/PAGESPEED_RESEARCH_PT-BR.md) and the
canonical `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` and
`protocols/PERFORMANCE_VALIDATION.md`. The supplied document is an input, not a
replacement for the Framework's policy. Official sources consulted:

- [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about):
  CrUX field data and Lighthouse laboratory data, 28-day collection and
  URL-to-origin fallback.
- [Web Vitals](https://web.dev/articles/vitals): field metrics and p75 targets.
- [Optimize LCP](https://web.dev/articles/optimize-lcp): diagnosis across the
  whole loading path.
- [Lighthouse scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring):
  metrics determine the score and results fluctuate with test conditions.

## Assessment

The existing foundation already covers separate mobile and desktop profiles,
representative routes, five comparable runs, p75 field metrics, limits of
emulation, anti-gaming, assets, fonts, rendering, third parties, caching and
accessibility. Its median 91 gate and 95 target are LF policy, not Google
requirements; the source document's 90 and 3–5 runs do not override them.

The reference adds practical diagnostic detail: decompose LCP into TTFB,
resource discovery, transfer and render delay; separate INP input delay,
processing and presentation; examine layout shifts beyond initial load; and
use waterfalls and traces to verify causal hypotheses. It also calls for
checking URL versus origin, comparing like-for-like builds, protecting real
functionality and monitoring production after the rolling window advances.
These are suitable for a reusable agent skill and targeted supplemental
guidance without introducing a new universal gate or promising a score.

## Integration

The bilingual `lf-web-performance` project skill supplies this diagnostic
workflow and routes back to the existing policy and protocol. It is included in
the project bootstrap for each supported adapter and language; package selection
includes the corresponding language's project-skills directory. The skill does
not require new tooling, alter acceptance thresholds or guarantee outcomes.
