# Framework map for agents

Purpose: navigate the Framework quickly. This is a summary of the current
repository, not a substitute for the linked contracts and source documents.
Start with the project instructions and load only the sources needed for the
task. Paths below are relative to the Framework root.

The complete source checkout, platform/language packages and generated client
projects have different contents. Packages include the selected runtime and
project-skill language; an EN-US package does not include PT-BR mirrors. Client
projects contain the selected guides and skills and refer to the external
Framework. The maintenance tools and `TESTING.md` listed below are available
in the complete checkout, not the smaller installer packages. Links to another
language in a package may open the versioned public source and require network access.

[Explore the interactive diagram](visual/framework.html) or
[open the rendered diagram (SVG)](FRAMEWORK_MAP.svg). The Mermaid source below
is authoritative; regenerate the SVG when it changes. The SVG uses HTML labels
inside `foreignObject`; some image converters or preview tools omit those labels.
Open it in a compatible browser or use the Mermaid source below in that case.
The interactive visual guides currently use Portuguese; the agent explainer
also has an [English text version](AI_AGENT_EXPLAINER_EN-US.md).

```mermaid
flowchart TD
    accTitle: LF Engineering Framework navigation
    accDescr: Project instructions route requests to knowledge, workflows, agents and contracts; bootstrap combines templates, locales, adapters and skills for client projects.
    U[User request] --> I[Project instructions<br/>AGENTS.md]
    I --> K[knowledge/INDEX.md<br/>knowledge/REGISTRY.md]
    K --> W[workflows/<br/>select applicable flow]
    W --> A[agents/<br/>select responsibilities]
    A --> C[protocols/ + schemas/<br/>updates and artifact contracts]
    C --> P[Client project work<br/>project repository + .ai/]
    B[setup.sh or setup.ps1] --> S[scripts/bootstrap.sh or .ps1]
    T[PROJECT_TEMPLATE/ + locales/] --> S
    D[adapters/ + project-skills/] --> S
    S --> P
    P -. framework read-only .-> K
    G[docs/ADR.md + CHANGELOG.md<br/>Framework decisions and history] -. governs changes .-> K
```

Text equivalent: a request is interpreted using project instructions, the
knowledge index and registry, and the applicable workflow, agents, protocols
and schemas. Separately, setup/bootstrap supplies a client project with template
files, a selected adapter and localized project skills. Client work stays in
its own repository and consults the Framework as a read-only library. Framework
maintenance is recorded in the ADR and changelog. The diagram is a navigation
map, not a mandatory linear execution sequence.

| Need | Start here | Follow when applicable |
| --- | --- | --- |
| Locate knowledge and agent responsibilities | `knowledge/INDEX.md`, `knowledge/REGISTRY.md` | `knowledge/*.md`, `agents/<agent>/`, `agents/AGENT_INTERACTION_MAP.md` |
| Select a project workflow | `workflows/` | Project `.ai/contracts.md`, state and upstream artifacts; `protocols/` and `schemas/` |
| Start or update a client project | `GET_STARTED.md`, `START_PROJECTS.en-US.md` | `setup.sh` / `setup.ps1`, `scripts/bootstrap.sh` / `bootstrap.ps1`, `PROJECT_TEMPLATE/`, selected `adapters/` |
| Find agent skills installed into clients | `project-skills/en-US/` | `locales/pt-BR/project-skills/`; bootstrap selects a language and adapter |
| Web experience, motion or simulation | `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` | `knowledge/ENGINEERING_MOTION_DESIGN.md` when applicable; `protocols/PERFORMANCE_VALIDATION.md` |
| Review or maintain the Framework | `AGENTS.md`, `docs/ADR.md`, `CHANGELOG.md` | `TESTING.md`, `scripts/validate-framework.sh` / `.ps1`, `scripts/check-docs.py`, `.github/` |
| Research provenance or evaluation | `docs/reference/`, `docs/evaluations/` | Treat reports as dated evidence; verify current source and project state. |

EN-US technical sources are canonical; `locales/pt-BR/` contains translated
mirrors. Framework-root maintenance and client-project state have different
boundaries: the root uses its public records, while clients maintain `.ai/` as
specified by their contracts. Never infer that a task requires every agent,
artifact, optional module or conditional review from this map alone.
