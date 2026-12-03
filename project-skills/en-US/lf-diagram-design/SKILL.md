---
name: lf-diagram-design
description: Plan, create or review diagrams and visual explanations with accurate relationships, accessible alternatives and evidence of rendered quality.
---

# LF Diagram Design

Use when a diagram or visual explanation is requested or materially clarifies a task. Read project instructions and `.ai/contracts.md`, locate the Framework through `LF_ENGINEERING.md`, and consult `knowledge/INDEX.md` and applicable quality and design guidance. Preserve the requested format and project tokens; follow `knowledge/ENGINEERING_QUALITY.md` for visual review. Markdown remains the LF default for explanations; create HTML visual explanations when explicitly requested.

1. Define audience, purpose, main message, scope and source of truth. Separate observed facts, inference and proposed design. Do not invent components, interactions, boundaries, quantities or outcomes; mark unknowns.
2. Choose the smallest useful representation: prose or table for simple comparisons; a sequence for messages over time, flowchart for decisions, state diagram for transitions, architecture for components and boundaries, or another type suited to the relationship. Preserve the user's requested notation and editable source. Use an overview and detail if necessary for comprehension; never omit essential facts merely to meet a fixed node count.
3. Establish consistent direction, labeled endpoints, relationships and arrow meanings. Distinguish actual from proposed components, synchronous from asynchronous flows or states where relevant. Identify units, scale, provenance and aggregation for numerical graphics. Avoid visual encodings that suggest precision or causality the evidence does not support.
4. Use hierarchy, spacing and alignment to make the path and groupings legible; route connections to avoid ambiguous crossings, labels and unrelated nodes. Preserve approved colors and typography; use emphasis intentionally, with more than color to convey meaning. Check text contrast and necessary graphical contrast against their actual adjacent surfaces, including transparency and each relevant theme.
5. Give informative diagrams an accessible name and a text alternative that conveys the essential relationships, values and conclusions; provide a longer description or structured data when a short label cannot carry them. Avoid relying on hover, color or animation for essential meaning. If motion is requested, follow `knowledge/ENGINEERING_MOTION_DESIGN.md` and preserve a meaningful reduced-motion/static state and accessible controls.
6. Check the source against the underlying facts, then inspect the rendered output at relevant viewport sizes and zoom: labels, clipping, overlap, connectors, ordering, legibility and contrast. Review exports or print separately when requested. Automated checks support but do not replace visual and semantic review; report unperformed checks and limitations. Do not fetch external resources, install tooling or replace a project's design system merely to make a diagram.

For complex image alternatives and contrast, consult [W3C WAI complex images](https://www.w3.org/WAI/tutorials/images/complex/), [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) and [use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).
