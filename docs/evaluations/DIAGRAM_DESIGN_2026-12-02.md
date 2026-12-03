# Diagram Design — evidence and LF evaluation

Research date: 2026-12-02. Upstream: [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design), `main` observed as `8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6` via `git ls-remote`. Web pages were read from `main`; this is a point-in-time reading, not a claim that the remote cannot change during inspection. No upstream scripts were executed or installed.

## What was inspected

- [README](https://github.com/cathrynlavery/diagram-design): describes an agent skill with 54 diagram types at inspection time, HTML/SVG outputs, import/export, multiple host integrations and a gallery. These are maintainer claims, not independent tests.
- [Skill entry point](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design/SKILL.md): routes by semantic pattern and visual type, applies a style system, complexity heuristics and source/geometry/render checks.
- [Semantic patterns](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design/references/semantic-patterns.md), [architecture](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design/references/type-architecture.md), [sequence](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design/references/type-sequence.md) and [style guide](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design/references/style-guide.md): representative, not exhaustive, inspection of routing, layout and accessibility claims.
- [MIT license](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/LICENSE): upstream permits reuse subject to retaining its notice. LF adopts independently expressed principles, not copied code or assets. Third-party assets have their own provenance and conditions.
- [Privacy policy](https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/PRIVACY.md): publisher states that templates can request Google Fonts and optional onboarding fetches a selected website. Standalone HTML does not necessarily mean offline or no external requests; no network behavior was independently tested.

## Transferable findings

| Finding | LF baseline | Adaptation and boundary |
| --- | --- | --- |
| Choose meaning and relationship before layout; use a table when it communicates better. | Existing visual artifact review checks correctness and legibility, but does not provide a general diagram selection workflow. | Add an opt-in skill that routes by question and audience. |
| Preserve readable endpoints, labels, boundaries and flow; verify output geometry and inspect a render. | `ENGINEERING_QUALITY.md` already requires source and rendered review. | Add targeted diagram checks; automated geometry is a signal, not proof of accuracy. |
| Semantic color roles and contrast vary by actual background. | `ENGINEERING_DESIGN_PERFORMANCE.md` preserves approved tokens and requires accessible contrast. | Preserve project tokens and meaning beyond color. Do not adopt upstream palette, fonts or automatic brand fetch. |
| Static output and accessible SVG naming aid access. | Existing motion and accessibility rules preserve essential information without animation. | Add textual equivalents for complex diagrams; short SVG title alone can be insufficient. |
| Restrained editorial style, grid, line routing and numerical budgets offer an upstream house style. | LF respects project design choices and required content. | Treat as optional heuristics, not universal prohibitions or fixed caps; retain Mermaid when appropriate. |
| HTML/SVG, import/export, validators and hosted fonts are upstream options. | LF defaults to Markdown for explanations and requires an explicit request for HTML visual explanations. | Preserve requested format, editable source, privacy and local delivery; do not install upstream tools. |

[W3C WAI complex images](https://www.w3.org/WAI/tutorials/images/complex/) describes short and long text alternatives for complex graphics; [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) applies to graphical parts required to understand content; [use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) explains why color cannot be the only visual signal. These sources do not certify upstream or LF output as conformant.

## Decision and limitations

The bilingual `lf-diagram-design` skill fills the general diagram-selection and review gap and complements, rather than replaces, `lf-system-design-learning`. It does not create a mandatory workflow phase, prescribe a particular renderer or copy upstream visual identity. This review did not audit every diagram type, run upstream validation or inspect generated examples; it therefore does not establish upstream quality, security, accessibility or performance across all formats.
