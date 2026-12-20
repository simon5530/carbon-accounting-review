"""Validator scope regressions with tiny synthetic repositories only."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from check_repo import check


class CheckScopeTests(unittest.TestCase):
    def fixture(self, root):
        package = root / 'skill/carbon-accounting-review'
        package.mkdir(parents=True)
        names = ['SKILL.md', 'README.md', 'GOVERNANCE.md', 'LICENSE']
        (root / 'skill-files.json').write_text(json.dumps(names))
        (package / 'SKILL.md').write_text('---\nname: carbon-accounting-review\nlicense: MIT-0\n---\n')
        for name in ['README.md', 'GOVERNANCE.md']:
            (package / name).write_text('Simon Huang\n')
        (package / 'LICENSE').write_text('MIT No Attribution · Simon Huang\n')
        (package / 'CHANGELOG.md').write_text('# Changelog\n')
        # Include changelog in the strict package set.
        (root / 'skill-files.json').write_text(json.dumps(names + ['CHANGELOG.md']))
        (root / 'docs').mkdir()
        return package

    def test_private_and_generated_markdown_never_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            for directory in ['review', 'backups', 'dist', '.git']:
                (root / directory).mkdir()
                (root / directory / 'unreadable.md').write_bytes(b'\xff')
            (root / 'unrelated.md').write_bytes(b'\xff')
            self.assertEqual(check(root)['packageFilesChecked'], 5)

    def test_document_symlink_rejected_before_content_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'source'
            root.mkdir()
            self.fixture(root)
            target = Path(tmp) / 'outside.md'
            target.write_bytes(b'\xff')
            (root / 'docs' / 'link.md').symlink_to(target)
            with self.assertRaisesRegex(ValueError, 'Out-of-scope documentation path'):
                check(root)


if __name__ == '__main__':
    unittest.main()
