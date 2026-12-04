from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("package_installers", ROOT / "scripts/package_installers.py")
package_installers = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(package_installers)
DOCS_SPEC = importlib.util.spec_from_file_location("check_docs", ROOT / "scripts/check-docs.py")
check_docs = importlib.util.module_from_spec(DOCS_SPEC)
DOCS_SPEC.loader.exec_module(check_docs)


class InstallerPackages(unittest.TestCase):
    def test_default_palette_has_32_bilingual_consistent_swatches(self):
        palette_dir = ROOT / "docs/reference/palettes"
        palette_csv = palette_dir / "lf-default-palette.csv"
        with palette_csv.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        css = (palette_dir / "lf-default-palette.css").read_text(encoding="utf-8")
        css_swatches = re.findall(r"--lf-palette-(\d{2}):\s*(#[0-9A-Fa-f]{6})", css)

        self.assertEqual(len(rows), 32)
        self.assertEqual(len({row["id"] for row in rows}), 32)
        self.assertEqual(len({row["hex"] for row in rows}), 32)
        self.assertEqual(len(css_swatches), 32)
        self.assertEqual(
            [(row["id"], row["hex"]) for row in rows],
            [(identifier, hex_value.upper()) for identifier, hex_value in css_swatches],
        )
        for row in rows:
            self.assertTrue(row["name_en"])
            self.assertTrue(row["name_pt_br"])
            self.assertEqual(
                (int(row["r"]), int(row["g"]), int(row["b"])),
                tuple(int(row["hex"][start:start + 2], 16) for start in (1, 3, 5)),
            )
        self.assertTrue((palette_dir / "lf-default-palette-source.png").is_file())

    def test_matrix_selects_only_requested_runtime_and_locale(self):
        mac_files = {path.relative_to(ROOT).as_posix() for path in package_installers.selected_files(ROOT, "macos", "en-US")}
        windows_files = {path.relative_to(ROOT).as_posix() for path in package_installers.selected_files(ROOT, "windows", "pt-BR")}

        self.assertIn("scripts/bootstrap.sh", mac_files)
        self.assertIn("setup.sh", mac_files)
        self.assertIn("docs/security-audit/gerar_relatorio.py", mac_files)
        self.assertIn("docs/security-audit/gerar_relatorio.py", windows_files)
        self.assertIn("docs/ADR.md", mac_files)
        self.assertIn("docs/AI_AGENT_EXPLAINER_EN-US.md", mac_files)
        for path in ("docs/FRAMEWORK_MAP.md", "docs/FRAMEWORK_MAP.svg", "docs/AI_AGENT_EXPLAINER_PT-BR.md", "docs/visual/framework.html", "docs/visual/agente-ia.html", "docs/visual/diagramas.css", "docs/visual/diagramas.js"):
            self.assertIn(path, mac_files)
        self.assertIn("docs/reference/palettes/lf-default-palette.css", mac_files)
        self.assertIn("docs/reference/palettes/lf-default-palette.csv", mac_files)
        self.assertIn("docs/reference/palettes/lf-default-palette-source.png", mac_files)
        self.assertIn("GET_STARTED.md", mac_files)
        self.assertIn("FIRST_PROMPT_TEMPLATE.md", mac_files)
        self.assertIn("START_PROJECTS.en-US.md", mac_files)
        self.assertIn("project-skills/en-US/lf-project-onboarding/SKILL.md", mac_files)
        self.assertIn("project-skills/en-US/lf-delivery-review/SKILL.md", mac_files)
        self.assertNotIn("scripts/bootstrap.ps1", mac_files)
        self.assertNotIn("setup.ps1", mac_files)
        self.assertFalse(any(path.startswith("locales/pt-BR/") for path in mac_files))

        self.assertIn("scripts/bootstrap.ps1", windows_files)
        self.assertIn("setup.ps1", windows_files)
        self.assertNotIn("scripts/bootstrap.sh", windows_files)
        self.assertNotIn("setup.sh", windows_files)
        self.assertIn("locales/pt-BR/PROJECT_TEMPLATE/AGENTS.md", windows_files)
        self.assertIn("locales/pt-BR/docs/ADR.md", windows_files)
        self.assertIn("docs/AI_AGENT_EXPLAINER_EN-US.md", windows_files)
        for path in ("docs/FRAMEWORK_MAP.md", "docs/FRAMEWORK_MAP.svg", "docs/AI_AGENT_EXPLAINER_PT-BR.md", "docs/visual/framework.html", "docs/visual/agente-ia.html", "docs/visual/diagramas.css", "docs/visual/diagramas.js"):
            self.assertIn(path, windows_files)
        self.assertIn("locales/pt-BR/public-docs/GET_STARTED.md", windows_files)
        self.assertIn("locales/pt-BR/public-docs/FIRST_PROMPT_TEMPLATE.md", windows_files)
        self.assertIn("locales/pt-BR/public-docs/START_PROJECTS.md", windows_files)
        self.assertIn(
            "locales/pt-BR/project-skills/lf-project-onboarding/SKILL.md", windows_files
        )
        self.assertNotIn("project-skills/en-US/lf-project-onboarding/SKILL.md", windows_files)
        self.assertIn("PROJECT_TEMPLATE/AGENTS.md", windows_files)
        self.assertIn("docs/reference/palettes/lf-default-palette.css", windows_files)
        self.assertIn("docs/reference/palettes/lf-default-palette.csv", windows_files)
        self.assertIn("docs/reference/palettes/lf-default-palette-source.png", windows_files)

    def test_archives_include_a_matching_manifest(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            archives = package_installers.build_matrix(ROOT, output, "v9.8.7")
            self.assertEqual(len(archives), 6)
            self.assertEqual(
                {archive.name for archive in archives},
                {
                    f"lf-engineering-framework-v9.8.7-{platform}-{language}.{extension}"
                    for platform in package_installers.PLATFORMS
                    for language in package_installers.LANGUAGES
                    for extension in (["zip"] if platform == "windows" else ["tar.gz"])
                },
            )
            posix_archive = next(path for path in archives if "-linux-en-US." in path.name)
            windows_en_archive = next(path for path in archives if "-windows-en-US." in path.name)
            windows_archive = next(path for path in archives if "-windows-pt-BR." in path.name)

            with tarfile.open(posix_archive, "r:gz") as archive:
                members = archive.getnames()
                manifest_member = archive.extractfile("lf-engineering-framework/framework-manifest.json")
                self.assertIsNotNone(manifest_member)
                posix_manifest = json.loads(manifest_member.read().decode("utf-8"))
            self.assertEqual(posix_manifest["target_platform"], "linux")
            self.assertEqual(posix_manifest["language"], "en-US")
            self.assertEqual(posix_manifest["framework_version"], "v9.8.7")
            self.assertTrue(all(name.startswith("lf-engineering-framework/") for name in members))
            self.assertFalse(any(name.endswith("bootstrap.ps1") for name in members))
            self.assertIn("lf-engineering-framework/GET_STARTED.md", members)
            self.assertIn("lf-engineering-framework/FIRST_PROMPT_TEMPLATE.md", members)
            self.assertIn("lf-engineering-framework/START_PROJECTS.en-US.md", members)
            self.assertIn(
                "lf-engineering-framework/project-skills/en-US/lf-project-onboarding/SKILL.md",
                members,
            )
            self.assertFalse(any("locales/pt-BR/project-skills/" in name for name in members))

            with zipfile.ZipFile(windows_en_archive) as archive:
                english_guide = archive.read("lf-engineering-framework/GET_STARTED.md").decode("utf-8")
                english_prompt = archive.read("lf-engineering-framework/FIRST_PROMPT_TEMPLATE.md").decode("utf-8")
                self.assertIn("/blob/v9.8.7/locales/pt-BR/public-docs/GET_STARTED.md", english_guide)
                self.assertIn("/blob/v9.8.7/locales/pt-BR/public-docs/FIRST_PROMPT_TEMPLATE.md", english_prompt)
                self.assertFalse(any(name.startswith("lf-engineering-framework/locales/pt-BR/") for name in archive.namelist()))

            with zipfile.ZipFile(windows_archive) as archive:
                members = archive.namelist()
                windows_manifest = json.loads(archive.read("lf-engineering-framework/framework-manifest.json"))
            self.assertEqual(windows_manifest["target_platform"], "windows")
            self.assertEqual(windows_manifest["language"], "pt-BR")
            self.assertEqual(windows_manifest["framework_version"], "v9.8.7")
            self.assertTrue(
                any(
                    name.endswith("/locales/pt-BR/project-skills/lf-project-onboarding/SKILL.md")
                    for name in members
                )
            )
            self.assertFalse(any("/project-skills/en-US/" in name for name in members))
            self.assertIn("lf-engineering-framework/locales/pt-BR/PROJECT_TEMPLATE/AGENTS.md", members)
            self.assertIn("lf-engineering-framework/locales/pt-BR/public-docs/GET_STARTED.md", members)
            self.assertIn("lf-engineering-framework/locales/pt-BR/public-docs/FIRST_PROMPT_TEMPLATE.md", members)
            self.assertIn("lf-engineering-framework/locales/pt-BR/public-docs/START_PROJECTS.md", members)
            self.assertFalse(any(name.endswith("bootstrap.sh") for name in members))

            adapters = ("codex", "claude", "gemini", "opencode")
            adapter_index = 0
            host_platform = {
                "win32": "windows",
                "darwin": "macos",
            }.get(sys.platform, "linux")
            for platform in package_installers.PLATFORMS:
                for language in package_installers.LANGUAGES:
                    archive_path = next(
                        path for path in archives
                        if f"-{platform}-{language}." in path.name
                    )
                    extract_root = output / f"extracted-{platform}-{language}"
                    extract_root.mkdir()
                    if platform == "windows":
                        with zipfile.ZipFile(archive_path) as archive:
                            archive.extractall(extract_root)
                    else:
                        with tarfile.open(archive_path, "r:gz") as archive:
                            archive.extractall(extract_root)
                    package_root = extract_root / "lf-engineering-framework"
                    link_errors = []
                    for document in package_root.rglob("*.md"):
                        link_errors.extend(check_docs.link_errors(document, package_root))
                    self.assertEqual(link_errors, [], f"{platform}/{language}: {link_errors}")
                    if language == "en-US":
                        for source, (original, destination) in package_installers.LOCALIZED_PUBLIC_DOCS.items():
                            source_content = (ROOT / source).read_text(encoding="utf-8")
                            if f"]({original})" not in source_content:
                                continue
                            content = (package_root / source).read_text(encoding="utf-8")
                            self.assertIn(f"/blob/v9.8.7/{destination}", content)
                            self.assertTrue((ROOT / destination).is_file())
                        for source in ("CHANGELOG.md", "docs/ADR.md"):
                            original, _ = package_installers.LOCALIZED_PUBLIC_DOCS[source]
                            self.assertIn(f"]({original})", (ROOT / source).read_text(encoding="utf-8"))
                        # A same-named project template must not be rewritten.
                        self.assertEqual(
                            (package_root / "PROJECT_TEMPLATE/docs/ADR.md").read_bytes(),
                            (ROOT / "PROJECT_TEMPLATE/docs/ADR.md").read_bytes(),
                        )
                    else:
                        self.assertIn(
                            "](../locales/pt-BR/docs/ADR.md)",
                            (package_root / "docs/ADR.md").read_text(encoding="utf-8"),
                        )
                    with (package_root / "framework-manifest.json").open(encoding="utf-8") as stream:
                        package_manifest = json.load(stream)
                    actual_files = {
                        path.relative_to(package_root).as_posix()
                        for path in package_root.rglob("*")
                        if path.is_file() and path.name != "framework-manifest.json"
                    }
                    self.assertEqual(set(package_manifest["files"]), actual_files)
                    self.assertEqual(len(package_manifest["files"]), len(actual_files))
                    self.assertEqual(package_manifest["target_platform"], platform)
                    self.assertEqual(package_manifest["language"], language)
                    self.assertEqual(package_manifest["framework_version"], "v9.8.7")
                    for palette_asset in (
                        "docs/reference/palettes/lf-default-palette.css",
                        "docs/reference/palettes/lf-default-palette.csv",
                        "docs/reference/palettes/lf-default-palette-source.png",
                    ):
                        self.assertTrue((package_root / palette_asset).is_file(), palette_asset)
                        self.assertIn(palette_asset, package_manifest["files"])
                    target = output / f"project-{platform}-{language}"
                    adapter = adapters[adapter_index % len(adapters)]
                    adapter_index += 1

                    # Run each platform's installer on its native runner. The
                    # Windows shell cannot faithfully exercise POSIX bootstrap
                    # paths, and emulating a foreign platform hides path bugs.
                    if platform != host_platform:
                        continue

                    if platform == "windows":
                        powershell = shutil.which("pwsh") or shutil.which("powershell")
                        if not powershell:
                            continue
                        command = [
                            powershell,
                            "-NoLogo",
                            "-NoProfile",
                            "-File",
                            str(package_root / "scripts/bootstrap.ps1"),
                            "-FrameworkPath",
                            str(package_root),
                            "-TargetPath",
                            str(target),
                            "-Language",
                            language,
                            "-Adapter",
                            adapter,
                            "-Apply",
                        ]
                    else:
                        command = [
                            "sh",
                            str(package_root / "scripts/bootstrap.sh"),
                            "--framework-path",
                            str(package_root),
                            "--target",
                            str(target),
                            "--language",
                            language,
                            "--adapter",
                            adapter,
                            "--apply",
                        ]
                    result = subprocess.run(
                        command,
                        cwd=output,
                        text=True,
                        capture_output=True,
                        timeout=60,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    for palette_asset in (
                        "docs/reference/palettes/lf-default-palette.css",
                        "docs/reference/palettes/lf-default-palette.csv",
                        "docs/reference/palettes/lf-default-palette-source.png",
                    ):
                        self.assertFalse((target / palette_asset).exists(), palette_asset)

                    record = (target / ".ai/framework-installation.md").read_text(encoding="utf-8")
                    guide = (target / "START_PROJECTS.md").read_text(encoding="utf-8")
                    self.assertIn("Framework source:", record)
                    self.assertIn("/tree/v9.8.7", record)
                    self.assertNotIn(str(package_root), record)
                    self.assertIn("/blob/v9.8.7/", guide)
                    self.assertNotIn(str(package_root), guide)
                    self.assertNotIn("file://", guide)
                    project_link_errors = []
                    for document in target.rglob("*.md"):
                        project_link_errors.extend(check_docs.link_errors(document, target))
                    self.assertEqual(project_link_errors, [], f"{platform}/{language}: {project_link_errors}")
                    skill_root = ".claude/skills" if adapter == "claude" else ".agents/skills"
                    skill_files = sorted((target / skill_root).rglob("SKILL.md"))
                    self.assertEqual(len(skill_files), 9)
                    self.assertEqual(
                        {path.parent.name for path in skill_files},
                        {
                            "lf-project-onboarding",
                            "lf-project-planning",
                            "lf-approved-implementation",
                            "lf-delivery-review",
                            "lf-design",
                            "lf-security-review",
                            "lf-web-performance",
                            "lf-system-design-learning",
                            "lf-diagram-design",
                        },
                    )
                    for skill_file in skill_files:
                        lines = skill_file.read_text(encoding="utf-8").splitlines()
                        self.assertEqual(lines[0], "---", skill_file)
                        metadata_end = lines.index("---", 1)
                        metadata = lines[1:metadata_end]
                        self.assertIn("name: " + skill_file.parent.name, metadata)
                        descriptions = [line.partition(":")[2].strip() for line in metadata if line.startswith("description:")]
                        self.assertEqual(len(descriptions), 1, skill_file)
                        self.assertTrue(descriptions[0], skill_file)
                        self.assertTrue("\n".join(lines[metadata_end + 1 :]).strip(), skill_file)
                    self.assertTrue((target / "AGENTS.md").is_file())
                    self.assertFalse((target / "knowledge").exists())
                    if adapter == "codex":
                        self.assertFalse((target / "CLAUDE.md").exists())
                        self.assertFalse((target / "GEMINI.md").exists())
                    elif adapter == "claude":
                        self.assertTrue((target / "CLAUDE.md").is_file())
                    elif adapter == "gemini":
                        self.assertTrue((target / "GEMINI.md").is_file())
                    else:
                        opencode_config = json.loads(
                            (target / "opencode.jsonc").read_text(encoding="utf-8")
                        )
                        self.assertEqual(
                            opencode_config["references"]["lf-engineering-framework"]["branch"],
                            "v9.8.7",
                        )
                        permission_entries = {
                            (item["action"], item["resource"], item["effect"])
                            for item in opencode_config["permissions"]
                        }
                        resource = "*/repos/github.com/LeandroFernandess/LF-Engineering-Framework/*"
                        self.assertTrue(
                            {
                                ("external_directory", resource, "allow"),
                                ("read", resource, "allow"),
                                ("edit", resource, "deny"),
                            }.issubset(permission_entries)
                        )
                    for document in target.rglob("*.md"):
                        content = document.read_text(encoding="utf-8")
                        self.assertNotIn(str(package_root), content, document)
                        self.assertNotIn("file://", content, document)

    @unittest.skipIf(sys.platform == "win32", "release packaging uses a POSIX shell")
    def test_release_packages_exclude_ignored_worktree_files(self):
        # Reproduce a clean Git checkout with an ignored cache inside a packaged
        # directory. The release must contain only the committed source snapshot.
        with tempfile.TemporaryDirectory() as temporary:
            temp_root = Path(temporary)
            repository = temp_root / "repository"
            repository.mkdir()
            tracked = subprocess.check_output(
                ["git", "-C", str(ROOT), "ls-files", "-z"]
            ).decode("utf-8").split("\0")
            for name in filter(None, tracked):
                source = ROOT / name
                destination = repository / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)
            subprocess.run(["git", "init", "-q", str(repository)], check=True)
            subprocess.run(["git", "-C", str(repository), "add", "-f", "."], check=True)
            subprocess.run(
                ["git", "-C", str(repository), "-c", "user.name=Test",
                 "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
                 "commit", "-qm", "Fixture"],
                check=True,
            )
            ignored = repository / "agents/__pycache__/private-cache.pyc"
            ignored.parent.mkdir()
            ignored.write_bytes(b"local cache must not be published")
            subprocess.run(["git", "-C", str(repository), "check-ignore", "-q", str(ignored)], check=True)
            self.assertEqual(subprocess.check_output(["git", "-C", str(repository), "status", "--porcelain"]), b"")

            output = temp_root / "dist"
            subprocess.run(
                ["sh", str(repository / "scripts/package-release.sh"), "v9.8.7", str(output)],
                check=True, capture_output=True, text=True, timeout=120,
            )
            archives = list(output.glob("*.tar.gz")) + list(output.glob("*.zip"))
            self.assertEqual(len(archives), 8)
            checksum_rows = (output / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
            checksums = {}
            for row in checksum_rows:
                digest, name = row.split(maxsplit=1)
                name = name.lstrip("*")
                self.assertNotIn(name, checksums)
                checksums[name] = digest.lower()
            self.assertEqual(set(checksums), {path.name for path in archives})
            for archive_path in archives:
                self.assertEqual(hashlib.sha256(archive_path.read_bytes()).hexdigest(), checksums[archive_path.name])
                if archive_path.name.endswith(".zip"):
                    with zipfile.ZipFile(archive_path) as archive:
                        names = archive.namelist()
                else:
                    with tarfile.open(archive_path, "r:gz") as archive:
                        names = archive.getnames()
                self.assertFalse(any("private-cache.pyc" in name for name in names), archive_path.name)

    def test_invalid_version_and_symbolic_links_are_rejected(self):
        with self.assertRaises(ValueError):
            package_installers.build_archive(ROOT, Path(tempfile.gettempdir()), "latest", "linux", "en-US")

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "AGENTS.md").write_text("instructions", encoding="utf-8")
            (root / "LICENSE").write_text("license", encoding="utf-8")
            (root / "CHANGELOG.md").write_text("changes", encoding="utf-8")
            (root / "GET_STARTED.md").write_text("guide", encoding="utf-8")
            (root / "FIRST_PROMPT_TEMPLATE.md").write_text("prompt", encoding="utf-8")
            (root / "START_PROJECTS.en-US.md").write_text("manual", encoding="utf-8")
            (root / "docs/reference").mkdir(parents=True)
            (root / "docs/ADR.md").write_text("decisions", encoding="utf-8")
            for filename in ("FRAMEWORK_MAP.md", "FRAMEWORK_MAP.svg", "AI_AGENT_EXPLAINER_PT-BR.md", "AI_AGENT_EXPLAINER_EN-US.md"):
                shutil.copy2(ROOT / "docs" / filename, root / "docs" / filename)
            shutil.copytree(ROOT / "docs/visual", root / "docs/visual")
            (root / "docs/security-audit").mkdir()
            shutil.copy2(ROOT / "docs/security-audit/gerar_relatorio.py", root / "docs/security-audit/gerar_relatorio.py")
            (root / "docs/reference/LF_DESIGN_PERFORMANCE_GUIDE.md").write_text("reference", encoding="utf-8")
            palette_dir = root / "docs/reference/palettes"
            palette_dir.mkdir()
            for palette_asset in (
                "lf-default-palette.css",
                "lf-default-palette.csv",
                "lf-default-palette-source.png",
            ):
                shutil.copy2(
                    ROOT / "docs/reference/palettes" / palette_asset,
                    palette_dir / palette_asset,
                )
            for directory in package_installers.CORE_DIRECTORIES:
                (root / directory).mkdir(parents=True)
            (root / "scripts/i18n").mkdir(parents=True)
            (root / "scripts/i18n/setup.tsv").write_text("", encoding="utf-8")
            (root / "scripts/bootstrap.sh").write_text("", encoding="utf-8")
            (root / "setup.sh").write_text("", encoding="utf-8")
            (root / "project-skills/en-US/lf-project-onboarding").mkdir(parents=True)
            (root / "project-skills/en-US/lf-project-onboarding/SKILL.md").write_text(
                "skill", encoding="utf-8"
            )
            (root / "agents/link.md").symlink_to(root / "AGENTS.md")
            with self.assertRaises(ValueError):
                package_installers.selected_files(root, "linux", "en-US")


if __name__ == "__main__":
    unittest.main()
