#!/usr/bin/env python3
"""Prepare a Pyramid Principle storyline using a scoped audit and source locators."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re


CASE_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]*\Z')


def require(value, value_type, name):
    if not isinstance(value, value_type):
        raise ValueError(f'{name} must be a {value_type.__name__}.')
    return value


def text(value, name):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f'{name} must be a nonempty single line of text.')
    return value.strip()


def case_id(value, name):
    if not isinstance(value, str) or CASE_ID.fullmatch(value) is None:
        raise ValueError(f'{name} must be a case ID using letters, digits, dot, underscore or hyphen.')
    return value


def markdown(value):
    return re.sub(r'([\\`*_#\[\]<>|])', r'\\\1', value)


def read_audit(data):
    data = require(data, dict, 'audit')
    if type(data.get('audit_version')) is not int or data['audit_version'] != 1:
        raise ValueError('Run mece-tree-audit with --format json to produce audit_version 1.')
    scope = text(data.get('scope'), 'audit scope')
    listed = [case_id(case, 'audit case_ids')
              for case in require(data.get('case_ids'), list, 'audit case_ids')]
    ids = set(listed)
    findings = require(data.get('findings'), list, 'audit findings')
    if findings:
        return scope, findings, {}

    branches = {}
    labels = set()
    for branch in require(data.get('branches'), list, 'audit branches'):
        branch = require(branch, dict, 'audit branch')
        category = text(branch.get('label'), 'branch label')
        if category.casefold() in labels:
            raise ValueError(f'Duplicate branch {category}. Rerun the category tree audit.')
        labels.add(category.casefold())
        branches[category] = [case_id(case, f'{category} case ID')
                              for case in require(branch.get('case_ids'), list, f'{category}.case_ids')]
    counts = Counter(case for cases in branches.values() for case in cases)
    if not ids or len(ids) != len(listed) or set(counts) != ids or any(count != 1 for count in counts.values()):
        raise ValueError('Audit branches must partition the listed cases. Rerun the category tree audit.')
    return scope, findings, branches


def blocked_report(scope, findings):
    lines = ['# Pyramid Principle storyline blocked', '', f'- Scope: {markdown(scope)}',
             f'- Unresolved category findings: {len(findings)}', '']
    for found in findings:
        found = require(found, dict, 'audit finding')
        kind = text(found.get('kind'), 'finding kind').replace('_', ' ').capitalize()
        path = ' / '.join(markdown(text(part, 'finding path'))
                          for part in require(found.get('path'), list, 'finding path'))
        ids = ', '.join(markdown(case_id(case, 'finding case ID'))
                        for case in require(found.get('case_ids'), list, 'finding case_ids'))
        lines.append(f'- {markdown(kind)} at {path}' + (f': {ids}' if ids else ''))
    lines += ['', 'Resolve these findings and generate a fresh JSON audit before building the storyline.']
    return '\n'.join(lines)


def argument_evidence(argument, category, owners, issues):
    accepted = {}
    seen = set()
    for entry in require(argument.get('evidence'), list, f'{category} evidence'):
        entry = require(entry, dict, 'evidence entry')
        case = case_id(entry.get('case_id'), 'evidence case_id')
        observation = text(entry.get('observation'), f'{case} observation')
        locator = entry.get('locator')
        if locator is not None:
            locator = text(locator, f'{case} locator')
        if case in seen:
            issues.append(f'{category}: duplicate evidence for {case}. Review the records.')
            accepted.pop(case, None)
            continue
        seen.add(case)
        owner = owners.get(case)
        if owner is None:
            issues.append(f'{category}: {case} is outside the audited universe.')
        elif owner != category:
            issues.append(f'{category}: {case} belongs to {owner}.')
        elif locator is None:
            issues.append(f'{category}: {case} needs a source locator.')
        else:
            accepted[case] = (observation, locator)
    return accepted


def report(audited, story):
    scope, findings, branches = read_audit(audited)
    if findings:
        return blocked_report(scope, findings)
    story = require(story, dict, 'storyline')
    if type(story.get('schema_version')) is not int or story['schema_version'] != 1:
        raise ValueError('Expected storyline schema_version 1.')
    question = text(story.get('question'), 'question')
    answer = text(story.get('answer'), 'answer')
    owners = {case: name for name, ids in branches.items() for case in ids}
    seen = set()
    sections = []
    issues = []
    for index, argument in enumerate(require(story.get('arguments'), list, 'arguments'), 1):
        argument = require(argument, dict, f'argument {index}')
        category = text(argument.get('category'), f'argument {index} category')
        if category not in branches:
            issues.append(f'{category}: no matching audited category.')
            continue
        if category in seen:
            raise ValueError(f'Duplicate argument for {category}. Supply one argument per category.')
        seen.add(category)
        point = text(argument.get('point'), f'{category} point')
        evidence = argument_evidence(argument, category, owners, issues)
        missing = [case for case in branches[category] if case not in evidence]
        if missing:
            issues.append(f'{category}: uncovered cases {", ".join(missing)}.')
        if not branches[category]:
            issues.append(f'{category}: no cases were assigned in the audit.')
        sections.append((category, point, evidence))
    for category in branches:
        if category not in seen:
            issues.append(f'{category}: no argument supplied for this audited category.')

    lines = ['# Pyramid Principle storyline', '', f'- Scope: {markdown(scope)}',
             f'- Question: {markdown(question)}', f'- Proposed answer: **{markdown(answer)}**', '',
             'Argument order follows the supplied storyline.', '']
    for number, (category, point, evidence) in enumerate(sections, 1):
        lines += [f'## {number}. {markdown(point)}', '', f'Category: {markdown(category)}', '']
        if evidence:
            for case, (observation, locator) in evidence.items():
                lines.append(f'- {markdown(case)}: {markdown(observation)} ({markdown(locator)})')
        else:
            lines.append('Source evidence is still needed for this argument.')
        lines.append('')
    lines += ['## Evidence review', '']
    if issues:
        lines += [f'- {markdown(issue)}' for issue in issues]
    else:
        lines.append('Each audited case has a supplied observation and source locator.')
    lines += ['', 'Review whether the observations support the arguments and whether the arguments support the answer.']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('audit', type=Path)
    parser.add_argument('storyline', type=Path)
    args = parser.parse_args()
    try:
        files = [json.loads(path.read_text(encoding='utf-8-sig')) for path in (args.audit, args.storyline)]
        print(report(*files))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
