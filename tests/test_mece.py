import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / 'examples'
AUDIT = ROOT / 'skills/mece-tree-audit/scripts/audit_tree.py'
STORY = ROOT / 'skills/pyramid-storyline/scripts/build_story.py'


def load_script(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def example(name):
    return json.loads((EXAMPLES / name).read_text(encoding='utf-8'))


audit_tool = load_script('audit_tree', AUDIT)
story_tool = load_script('build_story', STORY)


class MeceTests(unittest.TestCase):
    def run_script(self, script, *args):
        return subprocess.run([sys.executable, '-B', str(script), *map(str, args)],
                              cwd=ROOT, capture_output=True)

    def test_examples_are_exact_and_read_only(self):
        cases = [
            (AUDIT, [EXAMPLES / 'draft-tree.json'], 'draft-audit.md'),
            (AUDIT, [EXAMPLES / 'corrected-tree.json', '--format', 'json'], 'corrected-audit.json'),
            (STORY, [EXAMPLES / 'corrected-audit.json', EXAMPLES / 'storyline.json'], 'storyline.md'),
        ]
        original = {file: file.read_bytes() for file in EXAMPLES.glob('*.json')}
        for script, args, expected in cases:
            with self.subTest(expected=expected):
                result = self.run_script(script, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, (EXAMPLES / expected).read_bytes())
        self.assertEqual(original, {file: file.read_bytes() for file in original})

    def test_nested_split_has_its_own_scope(self):
        tree = example('corrected-tree.json')
        tree['categories'][0]['children'] = [
            {'label': 'Proof', 'case_ids': ['L01', 'L04']},
            {'label': 'Age', 'case_ids': ['L01', 'L02', 'L02', 'L99']},
        ]
        audit = audit_tool.audit(tree)
        findings = {entry['kind']: entry for entry in audit['findings']}
        self.assertEqual(findings['unassigned']['case_ids'], ['L03'])
        self.assertEqual(findings['unassigned']['path'], ['Root', 'Eligibility'])
        self.assertEqual(findings['outside_parent']['case_ids'], ['L04'])
        self.assertEqual(findings['unknown']['case_ids'], ['L99'])
        self.assertEqual(findings['duplicate_assignment']['case_ids'], ['L02'])
        self.assertEqual(findings['overlap']['case_ids'], ['L01'])
        self.assertEqual(findings['overlap']['categories'], ['Proof', 'Age'])

    def test_valid_nested_split_has_no_findings(self):
        tree = example('corrected-tree.json')
        tree['categories'][0]['children'] = [
            {'label': 'Address', 'case_ids': ['L01', 'L03']},
            {'label': 'Age', 'case_ids': ['L02']},
        ]
        self.assertEqual(audit_tool.audit(tree)['findings'], [])

    def test_case_ids_keep_case_and_duplicate_labels_ignore_case(self):
        tree = {'schema_version': 1, 'scope': 'Scoped cases', 'case_ids': ['X', 'x', 'X'], 'categories': [
            {'label': 'North', 'case_ids': ['X']}, {'label': 'north', 'case_ids': ['x']},
        ]}
        result = audit_tool.audit(tree)
        self.assertEqual(result['case_ids'], ['X', 'x'])
        self.assertEqual([entry['kind'] for entry in result['findings']], ['duplicate_universe', 'duplicate_label'])

    def test_audit_marks_up_special_labels_without_breaking_table(self):
        tree = example('draft-tree.json')
        tree['categories'][0]['label'] = 'Rules | criteria'
        text = audit_tool.report(audit_tool.audit(tree))
        self.assertIn(r'| Overlap | Root | L03 | Rules \| criteria, Account setup |', text)

    def test_empty_universe_and_malformed_child_fail(self):
        for mutate in ('case_ids', 'children'):
            with self.subTest(mutate=mutate):
                tree = example('draft-tree.json')
                if mutate == 'case_ids':
                    tree['case_ids'] = []
                else:
                    tree['categories'][0]['children'] = None
                with tempfile.TemporaryDirectory() as directory:
                    path = Path(directory) / 'tree.json'
                    path.write_text(json.dumps(tree), encoding='utf-8-sig')
                    result = self.run_script(AUDIT, path)
                self.assertEqual(result.returncode, 2)
                self.assertIn(b'Error:', result.stderr)
                self.assertNotIn(b'Traceback', result.stderr)

    def test_dirty_audit_blocks_storyline_and_names_findings(self):
        result = story_tool.report(audit_tool.audit(example('draft-tree.json')), example('storyline.json'))
        self.assertIn('Overlap at Root: L03', result)
        self.assertIn('Unassigned at Root: L08', result)
        self.assertNotIn('Proposed answer:', result)

    def test_false_clean_partition_is_rejected(self):
        result = audit_tool.audit(example('draft-tree.json'))
        result['findings'] = []
        with self.assertRaisesRegex(ValueError, 'partition the listed cases'):
            story_tool.report(result, example('storyline.json'))

    def test_argument_order_follows_input(self):
        story = example('storyline.json')
        story['arguments'].reverse()
        result = story_tool.report(example('corrected-audit.json'), story)
        self.assertIn('## 1. Confirm completion and show the next step', result)
        self.assertIn('## 3. Clarify eligibility checks before the form', result)

    def test_evidence_gaps_and_misassignments_stay_visible(self):
        story = example('storyline.json')
        evidence = story['arguments'][0]['evidence']
        evidence[0].pop('locator')
        evidence[1]['case_id'] = 'L04'
        evidence[2]['case_id'] = 'L99'
        story['arguments'].pop()
        result = story_tool.report(example('corrected-audit.json'), story)
        for finding in ('L01 needs a source locator', 'L04 belongs to Account setup',
                        'L99 is outside the audited universe', 'uncovered cases L01, L02, L03',
                        'Confirmation: no argument supplied'):
            with self.subTest(finding=finding):
                self.assertIn(finding, result)
        self.assertNotIn('Each audited case has a supplied observation', result)

    def test_duplicate_evidence_excludes_ambiguous_claim(self):
        story = example('storyline.json')
        evidence = story['arguments'][0]['evidence']
        evidence.append({**evidence[0], 'observation': 'A conflicting observation.'})
        result = story_tool.report(example('corrected-audit.json'), story)
        self.assertIn('duplicate evidence for L01', result)
        self.assertNotIn('A conflicting observation.', result)
        self.assertNotIn(evidence[0]['observation'], result)


if __name__ == '__main__':
    unittest.main()
