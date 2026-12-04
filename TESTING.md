# Testing the LF Engineering System

Languages: [EN-US](TESTING.md) | [PT-BR](locales/pt-BR/public-docs/TESTING.md)

## Local validation

From the repository root on macOS/Linux. If the checkout directory has a custom
name such as `LF-Engineering-Framework`, `cd` into that directory first; the
scripts locate the Framework relative to themselves and do not require a fixed
folder name:

```sh
./scripts/validate-framework.sh
./scripts/test-bootstrap.sh
```

On Windows PowerShell:

```powershell
.\scripts\validate-framework.ps1
.\scripts\test-bootstrap.ps1
```

On macOS, if the local PowerShell creates `StartupProfileData-NonInteractive`
in its working directory, start these commands from a temporary directory and
pass the absolute paths to the scripts. PowerShell can create this file before
the scripts begin; remove the temporary file after the process exits.

Run the dynamic inspector regression tests (Python 3.10+; standard library only):

```sh
python3 -m unittest discover -s docs/security-audit -p 'test_*.py' -v
```

In Windows PowerShell, use `python` instead of `python3` if that is the installed
launcher name.

To inspect the current directory and overwrite its report, run from that project
directory. To inspect another project, pass `--project`:

```sh
python3 /path/to/LF-Engineering-Framework/docs/security-audit/gerar_relatorio.py
python3 /path/to/LF-Engineering-Framework/docs/security-audit/gerar_relatorio.py --project /path/to/project
```

The output defaults to `<project>/docs/security-audit/relatorio-auditoria-seguranca.pdf`
and is overwritten on each run. This is a local, preliminary static inspection,
not a complete QA-Security audit. The checked-in PDF was generated in a test run and is not audit evidence.
A local run generates a new preliminary report for the selected project.

## Covered scenarios

- Both setup assistants display the maintainer contact in help and in the
  startup header. Menus are vertical, accepted choices are highlighted,
  and `b` returns one step while preserving earlier answers. Bootstrap activity
  uses one line before the aligned preview; narrow/no-animation paths remain
  static.
- New project dry-run does not create the target directory.
- New project application copies the selected language template.
- PT-BR template selection, version-pinned public Framework links and
  machine-path-free project records.
- Codex, Claude, Gemini and OpenCode adapters through both interactive and
  direct bootstrap paths. A selection is required; blank and unsupported values
  fail before the target is created.
- Existing README, AGENTS, `.gitignore`, `.ai/`, documentation and CLI
  configuration preservation.
- Hidden state files and paths containing spaces.
- OpenCode remote-reference placeholder replacement, JSON parsing, version
  pinning and canonical Framework instructions; the standalone Framework-root
  tree and MCP configuration must remain absent.
- Invalid language and adapter rejection.
- Refusal to operate inside the Framework directory.
- PT-BR template file and structural parity for headings, tables, code fences
  and HTML comments.
- Structural parity for the PT-BR mirrors of `OVERVIEW.md`, `ROADMAP.md`,
  `CHANGELOG.md` and `docs/ADR.md`.
- The four supplemental Knowledge modules retain `Approved Optional` status and
  matching EN-US/PT-BR versions;
  their PT-BR mirrors are required and structurally checked separately. They
  remain outside the mandatory dependency graph, and this status does not
  authorize external-tool installation or integration.
- Framework boundary rejection through directory symlinks/junctions, including
  nested linked directories that could redirect template writes outside the
  selected target. Boundary tests provide a valid adapter and check the specific
  rejection reason, rather than accepting an unrelated setup error.
- Dynamic inspector uses current project data, overwrites prior output, redacts
  credential-shaped values, reports documentation/state indicators and rejects
  symlinked paths.
- Bootstrap restricts local-state directories/files to owner-only access on
  `--apply`, leaves existing content intact, and does not change permissions in
  dry-run mode.

Release archive generation is not exercised by these local validators. The
release workflow runs `scripts/package-release.sh` only after the exact tagged
commit passes the cross-platform CI matrix; the packaging script requires a
clean checkout. The Python suite also exercises the release packager in a
temporary Git repository on POSIX and verifies that ignored local files do not
enter any of its eight archives and recomputes their SHA-256 checksums; this
isolated test does not publish a release.

GitHub Actions repeats the validation on Ubuntu, macOS and Windows for every
push and pull request. The public `main` branch requires pull requests and the
three cross-platform validation checks. The release workflow also validates the exact tagged
commit on the same matrix before packaging. After successful validation and
packaging, the publish job runs automatically with `contents: write`; it does
not use a GitHub Environment or require a manual reviewer approval. A matching
stable tag push is the only release trigger and requires separate owner
authorization. The pull-request rule does not require an approving review so the
single maintainer can merge after checks pass. Restrict write/admin access and
reassess this policy before granting write access to another person. These access
controls remain separate from the workflow's validation gates.

## Assistant and documentation checks

```sh
python3 scripts/check-docs.py
python3 -m unittest discover -s scripts/tests -v
```

On Windows use `python` when that is the available launcher. Python is a
maintainer/CI dependency, not an assistant dependency. The CI matrix runs tests
on all three platforms. Pseudoterminal sessions run on POSIX; Windows runs native
bootstrap tests and redirected-input rejection tests. Before a release, manually
validate language selection, confirmation, cancellation, Ctrl+C, the
startup header and the static activity indicator in an interactive Windows Terminal. Check a
narrow POSIX terminal and a basic terminal with animation disabled as well.

Documentation checks cover local inline and reference links, headings and HTML
anchors outside fenced code. Literal template paths are not treated as links:
they refer to generated projects or the external library. External URLs are not
fetched. READMEs have different structures per language; their links and review
are checked without requiring heading parity.

The installer-package test extracts all six platform/language archives and checks
their local Markdown links and anchors. It also checks the version-pinned PT-BR
changelog and ADR URLs in EN-US packages against paths in the source checkout;
it does not fetch those URLs or prove that a prospective tag is published.
Package bootstraps run only on their native test platform. For a release, build
all archives from the clean candidate commit, check manifests and checksums,
and verify the published versioned URLs after the tag is available.

Despite their `.tsv` names, `scripts/translation-pairs.tsv` and
`scripts/public-document-pairs.tsv` contain `source|translation` rows;
`scripts/i18n/setup.tsv` uses tab-separated fields. Preserve those formats when
updating the inventories.

`locales/translation-review.json` records reviewed-pair hashes. After changing
one, compare source and translation, record renewed review and update the SHA-256
hashes. Never refresh hashes solely to silence a failing check.
