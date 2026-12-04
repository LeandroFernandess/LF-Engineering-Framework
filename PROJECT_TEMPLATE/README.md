# Project Name

## Purpose

Describe the project objective, target users and primary outcome.

## Stack

Document the main technologies, runtime requirements and external services.

## Repository Structure

```text
.
├── AGENTS.md
├── LF_ENGINEERING.md
├── README.md
├── .ai/
└── docs/
```

The bootstrap records the selected language, adapter and official Framework
source in `.ai/framework-installation.md` when that file is absent. It does not
store a machine-specific installation location in project documentation.

## Engineering Process

This project uses the LF Engineering System for agent-assisted planning,
documentation, review and delivery validation. The Framework is CLI-neutral;
OpenCode, Codex, Claude Code, Gemini CLI and other compatible assistants can use
the same project documents through adapters. The bootstrap requires selecting
one explicitly. Visual projects use the design-performance module. Web surfaces
validate mobile and desktop separately; non-web visual surfaces use the
project-specific evidence process in the performance protocol.
