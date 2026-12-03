# Designed to Scale — evidence and LF assessment

Date: 2026-12-02. Input: [Designed to Scale research](../reference/DESIGNED_TO_SCALE_RESEARCH_PT-BR.md).

## Evidence and limits

- [Primary: the published course](https://designed-to-scale.vercel.app/) describes an interactive course with step-through animated diagrams. Its page requires JavaScript; this research tool did not inspect the interactive scenes. The supplied document's direct inspection is a dated prior observation, not a new verification.
- [Primary: Dilum Sanjaya's portfolio](https://dilum.dev/) identifies and links the course. A search of the public [author profile](https://github.com/dilums) and web did not identify an official repository; this is not proof of nonexistence. The [community implementation](https://github.com/ravichow/system-design-labs) is not evidence of the original source.
- [Secondary technical audit](https://lijianfei.com/post/designed-to-scale-isometric-svg-engine/) reports implementation details from a dated bundle inspection, including SVG projection and path animation. These are not independently verified here, and should not become claims about the current implementation or mandatory technology choices.
- [W3C pause, stop, hide guidance](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) describes conditions for controlling moving and auto-updating content. It does not establish that the reference product conforms.

## Interpretation of the supplied study

The supplied study records a dated curriculum organized around foundations,
scaling, data, communication, reliability, architecture, security, delivery and
whole systems. Its lesson examples use a narrative, scene, indicators and
step controls; exact counts and availability may change. Those interface details
are the study's observation, not a fresh measurement by this evaluation.

| Pattern described in the study | Evidence or uncertainty | LF application |
| --- | --- | --- |
| A request or event moves between entities | The study reports an observed SVG scene; path sampling and animation loop are attributed to the secondary audit. Duration and current implementation are unverified. | Model the event and arrival state before choosing an implementation; provide a textual equivalent. |
| Step transitions change the scene, narration and metrics | The study reports these as visible teaching patterns. The data model is inferred, not the author's documented schema. | Derive them from consistent state and verify that the metric describes the shown scenario. |
| Replay, pause and step navigation | The study reports controls in the inspected lessons; comprehensive accessibility behavior is not established. | Specify and test keyboard operation, interruption and reduced-motion behavior for the requested experience. |
| Isometric projection and automatic framing | These details are reported by a secondary bundle audit and may have changed. | Consider stable spatial context when it helps; do not prescribe projection, a camera or an engine. |
| Numeric indicators | The study does not establish that the displayed numbers are real telemetry. | Label examples, simulations and measurements with units, assumptions and provenance. |

## Gap assessment and decision

`ENGINEERING_MOTION_DESIGN.md` already covers purposeful motion, reduced motion, user control, simulation fidelity, shared model state, independent numerical checks and conditional validation. `PERFORMANCE_VALIDATION.md` already separates profiles and evidence. These are sound foundations; the missing focused entry point is an educational workflow that turns sources into a concept model and coherent steps, ties explanatory values to their provenance and reviews referential integrity and accessible alternatives.

The bilingual `lf-system-design-learning` skill addresses that gap without introducing a new mandatory phase, a visual style, a framework, a fixed camera, an SVG engine, or a requirement to build simulations. The suggested step specification is an adaptable original starting point, not the source product's internal data format. It routes to existing LF contracts and preserves the distinction between an illustration and a validated engineering model.

Open questions include the original source's license, exact internal implementation, and current full curriculum and accessibility behavior. They were not established by this inspection and are not prerequisites for adopting general, independently expressed patterns.

## Original example: one declarative teaching step

This illustrative example is not telemetry or a reconstruction of the source
application. Its zero is an illustrative count, not a latency prediction. The
step starts with a resolver cache hit assumed; DNS behavior depends on actual
configuration and cache state.

```json
{
  "lessonId": "dns-cache-example",
  "learningObjective": "Explain the effect of a resolver cache hit",
  "entities": [{"id": "client"}, {"id": "resolver"}],
  "links": [{"id": "query", "from": "client", "to": "resolver"}],
  "steps": [{
    "id": "cache-hit",
    "purpose": "Show a response from the resolver cache",
    "before": "The resolver has a valid cached answer",
    "event": {"id": "lookup", "linkId": "query", "outcome": "cache-hit"},
    "after": "The resolver returns the cached answer to the client",
    "narration": "A valid cached answer avoids an upstream lookup in this example.",
    "metrics": [{"id": "upstreamQueries", "value": 0, "unit": "queries", "status": "illustrative"}],
    "tradeoff": "Cached data may need refreshing when its lifetime expires.",
    "textAlternative": "Client asks the resolver; the resolver replies from cache.",
    "verification": "Check link references, the assumed cache state and the displayed count."
  }]
}
```
