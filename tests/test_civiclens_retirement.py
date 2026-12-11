from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CivicLensRetirementTests(unittest.TestCase):
    def test_no_project_or_promotion_can_recreate_civiclens(self):
        self.assertFalse((ROOT / 'projects/civiclens').exists())
        for path in (ROOT / 'projects').rglob('*.yaml'):
            self.assertFalse('civiclens' in path.read_text().lower(), str(path.relative_to(ROOT)))

    def test_unrelated_products_remain(self):
        self.assertTrue((ROOT / 'projects/roamie').is_dir())
        self.assertTrue((ROOT / 'projects/kora').is_dir())


if __name__ == '__main__':
    unittest.main()
