import json
from pathlib import Path
import tempfile
import unittest

from test_skill import GATE, run

CATALOG = GATE.with_name("ui_catalog.py")


class CatalogTests(unittest.TestCase):
    def test_shipped_catalog_checks_all_variants(self):
        result = run(CATALOG)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("36 examples ready.", result.stdout)

    def test_catalog_g2_accepts_any_of_36_and_links_the_chosen_id(self):
        with tempfile.TemporaryDirectory() as directory:
            args = (GATE, "--project-dir", Path(directory))
            for command in (
                ("init",),
                ("request", "--gate", "G2", "--revision", "spec-v2", "--ui-catalog"),
            ):
                result = run(*args, *command)
                self.assertEqual(result.returncode, 0, result.stderr)
            status = run(*args, "status")
            revision = next(line.split()[-1] for line in status.stdout.splitlines() if line.strip().startswith("Revision:"))
            approve = (*args, "approve", "--gate", "G2", "--revision", revision,
                       "--approver", "Owner", "--evidence", "Chosen from catalog", "--design")
            invalid = run(*approve, "UI37")
            self.assertNotEqual(invalid.returncode, 0)
            valid = run(*approve, "UI36")
            self.assertEqual(valid.returncode, 0, valid.stderr)
            self.assertIn("G2 APPROVED", valid.stdout)
            checkpoint = json.loads((Path(directory) / ".pipeline/CHECKPOINT.json").read_text(encoding="utf-8"))
            self.assertEqual(checkpoint["selected_design"], "UI36")
            self.assertEqual(checkpoint["gates"]["G2"]["ui_catalog_scope"], "spec-v2")


if __name__ == "__main__":
    unittest.main()

