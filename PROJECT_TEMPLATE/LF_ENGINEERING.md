# LF Engineering System Context

This project uses the LF Engineering System as an external, read-only
engineering library. Its official source is the
[LF Engineering Framework repository](https://github.com/LeandroFernandess/LF-Engineering-Framework).

## Framework Source

Project documents do not store a machine-specific Framework location. When the
canonical repository is available in the current environment, use it to load
the agent, knowledge, workflow, protocol and schema sources listed below.
Otherwise, consult the official repository when available and state clearly
when a source could not be accessed.

## Canonical Sources

Consult the Framework's `knowledge/INDEX.md` before loading specific knowledge,
`knowledge/REGISTRY.md` before selecting agents or handoffs, and
`.ai/contracts.md` before creating or validating project artifacts.

The canonical Framework directories are:

- `agents/`: agent responsibilities and behavior.
- `knowledge/`: reusable engineering guidance.
- `workflows/`: lifecycle workflows.
- `protocols/`: handoff, task, decision and artifact update rules.
- `schemas/`: artifact structures and validation expectations.

## Project Boundary

- Work only inside the client project.
- Treat the LF Engineering System as read-only.
- Keep project-specific state in `.ai/` and project artifacts in `docs/`.
- Ask for confirmation before destructive operations.
- Require an approved plan before non-trivial implementation changes.

## Workflow

Use the Engineering Manager and Orchestrator to classify work and select the
workflow. Use specialized agents as needed, then route review, QA/security,
documentation and delivery readiness through the Tech Lead.
The Orchestrator is a role that the active assistant can assume when no
dedicated orchestrator is available; it does not require spawning agents or
installing tools. See `knowledge/REGISTRY.md` for the role and boundaries.

For visual projects, use the design-performance module and performance protocol.
For web surfaces validate mobile and desktop separately; for non-web visual
surfaces record project-specific evidence as defined by the protocol. For
non-visual projects, record non-applicability without inventing browser metrics.

When motion or an explicitly requested model-driven interactive visual simulator
is in scope, also use `knowledge/ENGINEERING_MOTION_DESIGN.md` for the relevant
conditional guidance and QA review. For simulators, use existing PRD, DESIGN and
ARCHITECTURE sections to record intended fidelity, model sources and validation
evidence. The module does not prescribe a library or add a workflow phase.

The same context can be loaded by any AI assistant or CLI. Vendor-specific
adapters are optional and must not replace this document.
