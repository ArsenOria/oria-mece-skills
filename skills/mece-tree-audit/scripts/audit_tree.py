#!/usr/bin/env python3
"""Check category partitions against an explicitly enumerated case universe."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re


CASE_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]*\Z')


def require(value, value_type, name):
    if not isinstance(value, value_type):
        raise ValueError(f'{name} must be a {value_type.__name__}.')
    return value


def label(value, name):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f'{name} must be a nonempty single line of text.')
    return value.strip()


def case_ids(value, name):
    values = require(value, list, name)
    if any(not isinstance(case, str) or CASE_ID.fullmatch(case) is None for case in values):
        raise ValueError(f'{name} must contain case IDs using letters, digits, dot, underscore or hyphen.')
    return values


def add_finding(findings, kind, path, ids, categories=()):
    findings.append({'kind': kind, 'path': path, 'case_ids': ids, 'categories': list(categories)})


def audit_level(children, parent_cases, universe, path, findings):
    entries = require(children, list, 'categories at ' + ' / '.join(path))
    branches = []
    assignments = defaultdict(list)
    by_label = defaultdict(list)
    for number, child in enumerate(entries, 1):
        item = require(child, dict, f'category {number} at {" / ".join(path)}')
        name = label(item.get('label'), f'category {number} label')
        ids = case_ids(item.get('case_ids'), f'{name}.case_ids')
        counts = Counter(ids)
        branch_path = path + [name]
        by_label[name.casefold()].append(name)
        repeated = [case for case, count in counts.items() if count > 1]
        if repeated:
            add_finding(findings, 'duplicate_assignment', branch_path, repeated)
        unknown = [case for case in counts if case not in universe]
        if unknown:
            add_finding(findings, 'unknown', branch_path, unknown)
        outside = [case for case in counts if case in universe and case not in parent_cases]
        if outside:
            add_finding(findings, 'outside_parent', branch_path, outside)
        for case in counts:
            assignments[case].append(name)
        branches.append({'label': name, 'case_ids': list(counts)})
        if 'children' in item and item['children'] != []:
            audit_level(item['children'], set(counts) & parent_cases, universe, branch_path, findings)

    for names in by_label.values():
        if len(names) > 1:
            add_finding(findings, 'duplicate_label', path, [], names)
    for case, names in assignments.items():
        if len(names) > 1:
            add_finding(findings, 'overlap', path, [case], names)
    missing = sorted(parent_cases - assignments.keys())
    if missing:
        add_finding(findings, 'unassigned', path, missing)
    return branches


def audit(data):
    data = require(data, dict, 'input')
    if type(data.get('schema_version')) is not int or data['schema_version'] != 1:
        raise ValueError('Expected category tree schema_version 1.')
    scope = label(data.get('scope'), 'scope')
    ids = case_ids(data.get('case_ids'), 'case_ids')
    if not ids:
        raise ValueError('case_ids must enumerate at least one case in scope.')
    counts = Counter(ids)
    findings = []
    repeated = [case for case, count in counts.items() if count > 1]
    if repeated:
        add_finding(findings, 'duplicate_universe', ['Root'], repeated)
    universe = set(counts)
    branches = audit_level(data.get('categories'), universe, universe, ['Root'], findings)
    return {'audit_version': 1, 'scope': scope, 'case_ids': list(counts), 'branches': branches, 'findings': findings}


def markdown(value):
    return re.sub(r'([\\`*_#\[\]<>|])', r'\\\1', value)


def report(result):
    lines = ['# MECE tree audit', '', f'- Scope: {markdown(result["scope"])}',
             f'- Cases in scope: {len(result["case_ids"])}',
             f'- Findings: {len(result["findings"])}', '', '## Top-level assignments', '']
    for branch in result['branches']:
        ids = ', '.join(markdown(case) for case in branch['case_ids']) or 'none'
        lines.append(f'- {markdown(branch["label"])}: {ids}')
    if not result['branches']:
        lines.append('No categories were supplied.')
    if result['findings']:
        lines += ['', '## Findings', '', '| Check | Level | Cases | Categories |', '| --- | --- | --- | --- |']
        for found in result['findings']:
            check = found['kind'].replace('_', ' ').capitalize()
            level = ' / '.join(markdown(part) for part in found['path'])
            ids = ', '.join(markdown(case) for case in found['case_ids']) or '—'
            categories = ', '.join(markdown(name) for name in found['categories']) or '—'
            lines.append(f'| {check} | {level} | {ids} | {categories} |')
    else:
        lines += ['', 'Each listed case is assigned once at every supplied split.']
    lines += ['', 'Review the category definitions and whether the supplied cases cover the intended population.']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tree', type=Path)
    parser.add_argument('--format', choices=('markdown', 'json'), default='markdown')
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.tree.read_text(encoding='utf-8-sig')))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f'Error: {exc}\n')
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.format == 'json' else report(result))


if __name__ == '__main__':
    main()
