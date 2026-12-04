# Architecture

This is a starter outline, not an approved architecture. Complete it against
`schemas/ARCHITECTURE.schema.md` and the applicable Software Architect guidance;
record missing information and justified non-applicability without inventing facts.

## Overview

Describe the proposed solution and its boundaries.

## Constraints

List technical, product, security and operational constraints.

## Components

List components, responsibilities, interfaces and data flows. For a model-driven
simulator, identify the authoritative model state and how geometry, labels,
gauges, charts and schematics derive from it; record important sources, units,
assumptions and implementation boundaries in the existing architecture sections.

## Data Model

Describe relevant data, ownership and integrity constraints, or mark this not applicable.

## Integrations

Describe external interfaces, boundaries and dependencies, or mark this not applicable.

## Security Model

Describe applicable trust boundaries, controls and unresolved risks.

## Performance Considerations

Identify relevant performance constraints and evidence; use the web-specific
section below only when applicable.

## Operational Considerations

Describe deployment, observability, recovery and operational constraints as applicable.

## Decisions

Link significant decisions to `docs/ADR.md`.

## Risks and Trade-Offs

Record risks, alternatives, trade-offs and mitigation or escalation paths.

## Validation Strategy

List tests, observability and runtime checks that will validate the design. For a
model-driven simulator, include independent numerical checks and visual evidence
that representative rendered states agree with the model; do not treat visual
similarity alone as proof of numerical correctness.

## Web Performance and Delivery (when applicable)

Document rendering strategy per route, JavaScript/CSS splitting, asset
variants, server/API response, cache boundaries, third-party activation,
mobile/desktop budgets and the measurement plan. QA-Security executes the
repeatable protocol in `protocols/PERFORMANCE_VALIDATION.md`.

## Motion Runtime and Integration (when applicable)

For motion in scope, record the selected implementation system and rationale,
existing dependencies or proposed additions, reduced-motion integration,
component/route lifecycle and cleanup, and any rendering or performance risks.
Do not select a library solely because it appears in Framework guidance.

## Handoff Notes

Identify the next owner, open decisions and evidence needed to proceed.
