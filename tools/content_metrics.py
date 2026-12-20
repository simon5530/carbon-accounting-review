#!/usr/bin/env python3
"""Compare maintained UTF-8 content to v1.1.2; no inference/runtime benchmark."""
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PREFIX = 'skill/carbon-accounting-review/'
BASELINE = 'v1.1.2'


def old(path):
    return subprocess.check_output(['git', 'show', BASELINE + ':' + path], cwd=ROOT)


def main():
    before_names = json.loads(old('skill-files.json'))
    after_names = json.loads((ROOT / 'skill-files.json').read_text())
    old_blobs = {n: old(PREFIX + n) for n in before_names}
    new_blobs = {n: (ROOT / PREFIX / n).read_bytes() for n in after_names}
    groups = {'entrypoint': ['SKILL.md'], 'readme_and_governance': ['README.md', 'GOVERNANCE.md'],
              'entire_maintained_package': sorted(set(before_names) | set(after_names))}
    metrics = {}
    for label, names in groups.items():
        before = sum(len(old_blobs.get(n, b'')) for n in names)
        after = sum(len(new_blobs.get(n, b'')) for n in names)
        metrics[label] = {'beforeBytes': before, 'afterBytes': after,
                          'reductionPercent': round((before - after) * 100 / before, 2),
                          'beforeOverAfter': round(before / after, 3)}
    return {'baseline': BASELINE, 'measure': 'UTF-8 bytes, not tokens or latency',
            'metrics': metrics, 'endToEndSpeedup': 'NOT MEASURED',
            'fixtureFilesUnchanged': all(old_blobs[n] == new_blobs[n] for n in before_names if n.startswith('examples/'))}


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
