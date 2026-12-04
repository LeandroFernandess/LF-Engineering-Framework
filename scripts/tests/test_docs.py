import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('check_docs', Path(__file__).parents[1] / 'check-docs.py')
docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(docs)


class DocumentationLinks(unittest.TestCase):
    def test_starter_templates_cover_canonical_schema_sections(self):
        root = Path(__file__).resolve().parents[2]
        cases = (
            ('', 'PRD.schema.md', 'PRD.md', '## Required Sections', {}),
            ('', 'ARCHITECTURE.schema.md', 'ARCHITECTURE.md', '## Required Sections', {
                'Architecture Overview': 'Overview',
                'Context and Constraints': 'Constraints',
                'System Components': 'Components',
                'Key Decisions': 'Decisions',
            }),
            ('', 'SPRINT.schema.md', 'SPRINTS.md', '## Required Sections', {}),
            ('locales/pt-BR', 'PRD.schema.md', 'PRD.md', '## Seções obrigatórias', {
                'Visão geral do produto': 'Visão do produto',
                'Declaração do problema': 'Definição do problema',
                'Metas': 'Objetivos',
                'Critérios de aceite': 'Critérios de aceitação',
            }),
            ('locales/pt-BR', 'ARCHITECTURE.schema.md', 'ARCHITECTURE.md', '## Seções obrigatórias', {
                'Visão geral da arquitetura': 'Visão geral',
                'Contexto e restrições': 'Restrições',
                'Componentes do sistema': 'Componentes',
                'Decisões principais': 'Decisões',
            }),
            ('locales/pt-BR', 'SPRINT.schema.md', 'SPRINTS.md', '## Seções obrigatórias', {
                'Critérios de aceite': 'Critérios de aceitação',
            }),
        )
        for locale, schema, template, required_heading, aliases in cases:
            with self.subTest(locale=locale, schema=schema, template=template):
                schema_text = (root / locale / 'schemas' / schema).read_text(encoding='utf-8')
                required = schema_text.split(required_heading, 1)[1].split('\n## ', 1)[0]
                sections = re.findall(r'^- (.+)$', required, re.M)
                headings = set(re.findall(
                    r'^#{2,3} (.+)$',
                    (root / locale / 'PROJECT_TEMPLATE/docs' / template).read_text(encoding='utf-8'),
                    re.M,
                ))
                self.assertTrue(sections, schema)
                self.assertEqual([name for name in sections if aliases.get(name, name) not in headings], [])

    def test_intake_classifications_match_context_and_existing_workflows(self):
        root = Path(__file__).resolve().parents[2]
        observed = []
        for locale, specs_heading, context_heading in (
            ('', '# Required Classification', '# Work Type Classification'),
            ('locales/pt-BR', '# Classificação Obrigatória', '# Classificação do tipo de trabalho'),
        ):
            for filename, heading in (('SPECS.md', specs_heading), ('CONTEXT.md', context_heading)):
                path = root / locale / 'agents/Engineering-Manager' / filename
                section = path.read_text(encoding='utf-8').split(heading, 1)[1].split('\n---', 1)[0]
                values = re.findall(r'^\* `([A-Z_]+)`$', section, re.M)
                self.assertEqual(len(values), len(set(values)), str(path))
                self.assertIn('TECH_DEBT_AUDIT', values, str(path))
                for value in values:
                    if value != 'UNKNOWN':
                        self.assertTrue((root / 'workflows' / f'{value}.md').is_file(), value)
                observed.append(values)
        self.assertTrue(all(values == observed[0] for values in observed[1:]), observed)

    def test_adr_indexes_cover_each_record_in_both_languages(self):
        root = Path(__file__).resolve().parents[2]
        for name in ('docs/ADR.md', 'locales/pt-BR/docs/ADR.md'):
            with self.subTest(document=name):
                text = (root / name).read_text(encoding='utf-8')
                records = re.findall(r'^## (ADR-\d+)\s*[-–—]', text, re.M)
                index = re.findall(r'^\| (ADR-\d+) \|', text, re.M)
                self.assertEqual(len(records), len(set(records)), 'Duplicate ADR records')
                self.assertEqual(len(index), len(set(index)), 'Duplicate ADR index entries')
                self.assertEqual(index, records, 'ADR index does not match record order')

    def test_recent_adrs_include_schema_fields(self):
        root = Path(__file__).resolve().parents[2]
        cases = (
            ('docs/ADR.md', ('Status', 'Date', 'Context', 'Decision',
                             'Alternatives Considered', 'Consequences', 'Related Artifacts')),
            ('locales/pt-BR/docs/ADR.md', ('Status', 'Data', 'Contexto', 'Decisão',
                                            'Alternativas consideradas', 'Consequências', 'Artefatos relacionados')),
        )
        for filename, fields in cases:
            text = (root / filename).read_text(encoding='utf-8')
            for adr in ('ADR-035', 'ADR-036'):
                with self.subTest(document=filename, adr=adr):
                    section = re.split(r'^## ' + adr + r'\s*[-–—].*$', text, maxsplit=1, flags=re.M)[1]
                    section = re.split(r'^## ADR-\d+\s*[-–—]', section, maxsplit=1, flags=re.M)[0]
                    headings = re.findall(r'^### (.+)$', section, re.M)
                    self.assertEqual([field for field in fields if field not in headings], [])

    def test_local_links_and_anchors(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            target = root / 'ação.md'
            target.write_text('# Instalação\n\n# Instalação\n\n<a id="custom"></a>\n', encoding='utf-8')
            source = root / 'README.md'
            source.write_text('[valid](a%C3%A7%C3%A3o.md#instalação-1)\n[custom](ação.md#custom)\n[missing](ação.md#bad)\n[ref]: absent.md\n```md\n[example](not-a-file.md)\n```\n', encoding='utf-8')
            errors = docs.link_errors(source, root)
            self.assertEqual(len(errors), 2, errors)
            self.assertIn('missing heading/anchor', errors[0])
            self.assertIn('missing local destination', errors[1])

    def test_code_headings_do_not_create_anchors(self):
        self.assertEqual(docs.anchors('# Real\n~~~\n# Fake\n~~~\n'), {'real'})

    def test_translation_review_requires_inventory_coverage_and_current_hashes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'scripts').mkdir()
            source = root / 'source.md'
            translation = root / 'translation.md'
            source.write_bytes(b'Canonical source\n')
            translation.write_bytes('Fonte canônica\n'.encode('utf-8'))
            (root / 'scripts/translation-pairs.tsv').write_text(
                'source.md|translation.md\n', encoding='utf-8')
            entry = {
                'source': 'source.md',
                'translation': 'translation.md',
                'source_sha256': docs.semantic_fingerprint(source),
                'translation_sha256': docs.semantic_fingerprint(translation),
                'scope': 'Meaning, identifiers and omissions reviewed',
            }
            (root / 'locales').mkdir()
            review_path = root / 'locales/translation-review.json'
            review_path.write_text(json.dumps({'reviewed_pairs': [entry]}), encoding='utf-8')
            errors, active, reviewed = docs.translation_review_errors(root)
            self.assertEqual(errors, [])
            self.assertEqual((active, reviewed), (1, 1))

            source.write_bytes(source.read_bytes().replace(b'\n', b'\r\n'))
            translation.write_bytes(translation.read_bytes().replace(b'\n', b'\r\n'))
            errors, _, _ = docs.translation_review_errors(root)
            self.assertEqual(errors, [])

            source.write_text('Changed source\n', encoding='utf-8')
            errors, _, _ = docs.translation_review_errors(root)
            self.assertTrue(any('changed since semantic review' in error for error in errors))

            review_path.write_text(json.dumps({'reviewed_pairs': []}), encoding='utf-8')
            errors, _, _ = docs.translation_review_errors(root)
            self.assertTrue(any('has no semantic review record' in error for error in errors))

    def test_translation_pair_inventory_rejects_duplicates_and_malformed_rows(self):
        with tempfile.TemporaryDirectory() as folder:
            inventory = Path(folder) / 'translation-pairs.tsv'
            inventory.write_text('a.md|pt/a.md\na.md|pt/a.md\ninvalid\n', encoding='utf-8')
            pairs, errors = docs.translation_pair_inventory(inventory)
            self.assertEqual(pairs, [('a.md', 'pt/a.md'), ('a.md', 'pt/a.md')])
            self.assertEqual(len(errors), 2)
