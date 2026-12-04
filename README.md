# LF Engineering System

Languages: [EN-US](README.md) | [PT-BR](README.pt-BR.md)

The LF Engineering System is a framework for AI-assisted software engineering. It defines engineering principles, reusable knowledge, specialized agents, workflows, protocols, schemas and project bootstrap templates.

The system is designed to be consumed by client projects as an external read-only engineering library.

This repository is the clean first public snapshot, released as `v1.5.0`. The
earlier private repository history, branches and tags were intentionally not
migrated; `v1.4.0` is historical context, not a release tag in this repository.

## Core Documents

- `docs/reference/LF_DESIGN_PERFORMANCE_GUIDE.md`: detailed Portuguese design/performance
  reference; adopted operational requirements are defined in the canonical
  knowledge module and protocol.
- `GET_STARTED.md`: prioritized OS-specific install steps and first-run package
  installer.
- `START_PROJECTS.en-US.md` and its PT-BR mirror: detailed manual setup and
  automation guide. The bootstrap also installs the selected-language guide
  into each client project as `START_PROJECTS.md`.
- `FIRST_PROMPT_TEMPLATE.md`: optional copy-ready first prompt for starting a
  project conversation after cloning the Framework; a localized copy is
  installed in the client project.
- `AGENTS.md`: project-level agent operating rules.
- `ROADMAP.md`: planned framework evolution.
- `CHANGELOG.md`: implemented framework changes.
- `OVERVIEW.md`: current release status, publication context and future graph-interface direction.
- `locales/pt-BR/public-docs/OVERVIEW.md`: overview and publication context in PT-BR.
- `docs/ADR.md`: architectural decisions and publication policy.
- `locales/pt-BR/public-docs/ROADMAP.md`: roadmap translation in PT-BR.
- `locales/pt-BR/public-docs/CHANGELOG.md`: changelog translation in PT-BR.
- `locales/pt-BR/docs/ADR.md`: architecture decision records in PT-BR.
- `CONTRIBUTING.md`: contribution and validation rules.
- `locales/pt-BR/public-docs/CONTRIBUTING.md`: contribution guidance in PT-BR.
- `SECURITY.md`: security expectations and private reporting guidance.
- `locales/pt-BR/public-docs/SECURITY.md`: security guidance in PT-BR.
- `TESTING.md`: local and CI test matrix.
- `locales/pt-BR/public-docs/TESTING.md`: local and CI test matrix in PT-BR.
- `locales/pt-BR/public-docs/`: translated public documentation.

## Repository Structure

```text
.
├── README.md
├── README.pt-BR.md
├── AGENTS.md
├── GET_STARTED.md
├── START_PROJECTS.en-US.md
├── project-skills/en-US/
├── PROJECT_TEMPLATE/
├── agents/
├── knowledge/
├── workflows/
├── protocols/
├── schemas/
├── adapters/
├── scripts/
├── docs/
│   └── ADR.md
├── locales/
│   ├── en-US/README.md
│   └── pt-BR/
│       ├── PROJECT_TEMPLATE/
│       ├── project-skills/
│       ├── agents/ knowledge/ workflows/ protocols/ schemas/
│       ├── public-docs/
│       └── docs/ADR.md
└── .github/
```

## Main Areas

- `PROJECT_TEMPLATE/`: base structure copied into new client projects.
- `project-skills/`: nine short EN-US project guidance skills; the PT-BR
  versions are under `locales/pt-BR/project-skills/`.
- `adapters/`: optional integrations for specific AI assistants or CLIs.
- `scripts/`: native macOS/Linux and Windows PowerShell bootstrap commands.
- `locales/`: PT-BR mirrors and public translations; EN-US canonical technical
  files remain in the root. `locales/en-US/README.md` is an index only.
- `agents/`: canonical documentation for every LF Engineering System agent.
- `knowledge/`: reusable engineering knowledge consumed by agents.
- `workflows/`: official workflow definitions for project work.
- `protocols/`: update protocols for workflow, handoff, tasks, decisions and artifacts, including conditional mobile/desktop performance and motion validation for web and visual projects.
- `schemas/`: canonical structures for engineering artifacts.
- `PROJECT_TEMPLATE/.ai/`: client-project coordination and state files copied by the bootstrap.
- `docs/`: Framework governance decisions and audit evidence.
- `docs/reference/`: non-normative source guides retained for provenance.
- `.github/`: CI validation and contribution templates.

## New and Existing Projects

Start with the [Get Started guide](GET_STARTED.md). It downloads a small
launcher, asks for the operating system and language, then installs the matching
release package into a separate Framework library folder. On macOS or Linux:

```sh
curl -fsSL https://raw.githubusercontent.com/LeandroFernandess/LF-Engineering-Framework/main/setup.sh -o lf-framework-setup.sh
sh ./lf-framework-setup.sh
```

On Windows PowerShell, follow the download and execution commands in
[GET_STARTED.md](GET_STARTED.md). The interactive assistant previews project
changes before applying them; existing files are preserved.

Release `v1.6.0` includes the platform/language packages. If a matching package
is unavailable, use the source-checkout fallback in GET_STARTED.md. The full
walkthrough for manual setup and automation remains in
[START_PROJECTS.en-US.md](START_PROJECTS.en-US.md).

The installer uses the latest published release, whose contents can differ from
this checkout. Release `v1.6.0` includes six project skills; this checkout has
nine, including three listed under `Unreleased` in the changelog. Consult the
release notes for the version being installed.

The assistant requires no Node.js or Python runtime. `--no-animation` and
`--no-color` (PowerShell: `-NoAnimation` and `-NoColor`) select a static
presentation, and `NO_COLOR` disables colors. Native `scripts/bootstrap.sh` and
`scripts/bootstrap.ps1` remain noninteractive, default to dry-run and keep
technical output in English.

The generated `.gitignore` excludes `.ai/state/`; existing projects keep their
own `.gitignore` and must adopt this rule manually if desired.

The bootstrap in this checkout also copies localized `START_PROJECTS.md` and
`FIRST_PROMPT_TEMPLATE.md` guides to the project root, plus nine project skills:
`lf-project-onboarding`, `lf-project-planning`, `lf-approved-implementation`,
`lf-delivery-review`, `lf-design`, `lf-diagram-design`, `lf-security-review`, `lf-system-design-learning` and `lf-web-performance`. Claude receives them under `.claude/skills/`; Codex,
Gemini and OpenCode receive them under `.agents/skills/`. Each small skill
routes to the external canonical Framework files using the versioned public
source recorded in `.ai/framework-installation.md`. The bootstrap preserves existing guide and
skill files, does not copy `GET_STARTED.md`, and does not import external skills
or copy full Framework directories into the project.

## Operating Rules

- Do not modify this framework from inside a client project unless explicitly approved.
- Keep framework changes traceable through `docs/ADR.md`, `CHANGELOG.md` and the publication documentation.
- Keep `knowledge/INDEX.md` and `knowledge/REGISTRY.md` aligned with available knowledge modules and agents.
- Keep `PROJECT_TEMPLATE/` aligned with the official startup workflow.
- Prefer incremental framework evolution based on real project evidence.
- For web surfaces, keep mobile and desktop performance evidence separate. For non-web visual interfaces, record project-specific evidence according to the performance protocol; automated scores are not guarantees.
- When motion or an explicitly requested model-driven interactive visual simulator is in scope, use the conditional guidance; no animation library, 3D pipeline or simulator is a Framework default.

## CLI compatibility

The Framework is CLI-neutral by default. OpenAI Codex can use `AGENTS.md`;
Anthropic Claude Code can use `CLAUDE.md`; Google Gemini CLI can use `GEMINI.md`;
OpenCode can use the optional `opencode.jsonc` adapter. Its instructions point
to canonical Framework agents and workflows; it does not install a separate
root `.opencode/` tree or Framework-level MCP configuration.

See `adapters/README.md` for the adapter matrix and
`adapters/opencode/README.md` for OpenCode setup details.

PT-BR template coverage and remaining translation work are documented in
`locales/pt-BR/TRANSLATION_STATUS.md`.

The canonical technical source remains EN-US in the root module directories;
PT-BR mirrors and translated public documents are grouped under `locales/pt-BR/`.
