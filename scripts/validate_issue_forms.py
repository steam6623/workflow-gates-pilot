#!/usr/bin/env python3
"""Validate the three GitHub Issue Forms in this repo (W-02 pilot)."""
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[2]
if not (ROOT / '.github' / 'ISSUE_TEMPLATE').is_dir():
    ROOT = Path(__file__).resolve().parents[1]
FORMS = ROOT / '.github' / 'ISSUE_TEMPLATE'
EXPECTED = {'task.yml', 'decision.yml', 'incident.yml'}

def main():
    files = sorted(FORMS.glob('*.yml'))
    got = {f.name for f in files}
    if got != EXPECTED:
        print(f'ERROR: expected {EXPECTED}, got {got}')
        return 1
    for f in files:
        data = yaml.safe_load(f.read_text(encoding='utf-8'))
        if not isinstance(data, dict) or not data.get('name') or not data.get('body'):
            print(f'ERROR: invalid issue form: {f}')
            return 1
        print('OK', f)
    print('issue forms: 3/3 OK')
    return 0

if __name__ == '__main__':
    sys.exit(main())
