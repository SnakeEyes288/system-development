import itertools
import json
from pathlib import Path
import tempfile
import unittest

from test_skill import GATE, run

MATRIX = GATE.with_name("ui_matrix.py")
GROUPS = (
    ("ui-ux-designer", "ui-ux-pro-max"),
    ("frontend-design", "design-taste-frontend", "hallmark"),
    ("impeccable", "web-design-guidelines"),
    ("design", "design-system", "ui-styling"),
)


class MatrixTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name)
        self.manifest = ".pipeline/ui/approval/matrix.json"
        self.path = self.project / self.manifest
        self.matrix("init")
        self.preview = self.project / "preview.html"
        self.preview.write_text("<html>Finalists UI01 UI02 UI03</html>", encoding="utf-8")

    def invoke(self, script, *args, code=0):
        result = run(script, "--project-dir", self.project, *args)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def matrix(self, command, code=0):
        return self.invoke(MATRIX, command, self.manifest, code=code)

    def gate(self, *args, code=0):
        return self.invoke(GATE, *args, code=code)

    def read_matrix(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def write_matrix(self, contents):
        self.path.write_text(json.dumps(contents), encoding="utf-8")

    def request(self, code=0):
        return self.gate("request", "--gate", "G2", "--subject", "preview.html",
                         "--ui-matrix", self.manifest, code=code)

    def fill_matrix(self):
        matrix = self.read_matrix()
        for key, row in matrix["variants"].items():
            file = self.project / row["experiment"]
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(f"<html>Review workflow for {key}</html>", encoding="utf-8")
            row["evidence"] = {skill: "Fixture verifies per-skill evidence." for skill in row["skills"].values()}
            row["status"] = "complete"
        matrix["finalists"] = ["UI01", "UI02", "UI03"]
        self.write_matrix(matrix)
        return matrix

    def g2_revision(self):
        state = json.loads((self.project / ".pipeline" / "CHECKPOINT.json").read_text(encoding="utf-8"))
        return state["gates"]["G2"]["revision"]

    def approve(self, revision, candidate, code=0):
        return self.gate("approve", "--gate", "G2", "--revision", revision,
                         "--approver", "Design owner", "--evidence", "Review 42",
                         "--design", candidate, code=code)

    def test_generates_every_combination_once_and_init_never_overwrites(self):
        matrix = self.read_matrix()
        by_id = matrix["variants"]
        expected = set(itertools.product(*GROUPS))
        records = list(by_id.values())
        actual = {(row["skills"]["ux"], row["skills"]["frontend"],
                   row["skills"]["review"], row["skills"]["system"]) for row in records}
        self.assertEqual(len(by_id), 36)
        self.assertEqual(actual, expected)
        self.assertTrue(all(row["status"] == "pending" for row in records))
        original = self.path.read_bytes()
        self.matrix("init", code=1)
        self.assertEqual(self.path.read_bytes(), original)

    def test_blocked_matrix_cannot_request_g2(self):
        self.gate("init")
        matrix = self.read_matrix()
        matrix["variants"]["UI07"].update(status="blocked", blocker="Guidelines source offline")
        self.write_matrix(matrix)
        self.assertIn("UI07: blocked (Guidelines source offline)", self.matrix("check", code=1))
        self.assertIn("UI07: blocked", self.request(code=1))
        state = json.loads((self.project / ".pipeline" / "CHECKPOINT.json").read_text(encoding="utf-8"))
        self.assertEqual(state["gates"]["G2"]["status"], "NOT_REQUESTED")

    def test_checker_rejects_wrong_skills_missing_evidence_and_reused_artifact(self):
        matrix = self.fill_matrix()
        row = matrix["variants"]["UI01"]
        row["skills"]["ux"] = "ui-ux-pro-max"
        self.write_matrix(matrix)
        self.assertIn("UI01: skill combination differs", self.matrix("check", code=1))
        row["skills"]["ux"] = "ui-ux-designer"
        del row["evidence"]["ui-ux-designer"]
        self.write_matrix(matrix)
        self.assertIn("UI01: evidence is required", self.matrix("check", code=1))
        row["evidence"]["ui-ux-designer"] = "Main flow verified"
        matrix["variants"]["UI02"]["experiment"] = row["experiment"]
        self.write_matrix(matrix)
        self.assertIn("UI02: experiment path is shared", self.matrix("check", code=1))

    def test_g2_binds_review_to_experiments_and_finalists(self):
        self.gate("init")
        matrix = self.fill_matrix()
        self.assertIn("All 36 variants ready", self.matrix("check"))
        self.gate("request", "--gate", "G1", "--revision", "spec-v1")
        self.gate("approve", "--gate", "G1", "--revision", "spec-v1",
                  "--approver", "Product owner", "--evidence", "Spec review")

        self.request()
        revision = self.g2_revision()
        self.assertIn("finalist ID", self.approve(revision, "UI04", code=1))
        self.assertIn("requires approval", self.gate(
            "waive", "--gate", "G2", "--revision", revision, "--evidence", "No UI", code=1,
        ))
        experiment = self.project / matrix["variants"]["UI36"]["experiment"]
        experiment.write_text("<html>Changed experiment</html>", encoding="utf-8")
        self.assertIn("prototype or UI matrix changed", self.approve(revision, "UI01", code=1))
        self.gate("request", "--gate", "G2", "--subject", "preview.html")
        revision_after = self.g2_revision()
        self.assertNotEqual(revision_after, revision)
        self.approve(revision_after, "UI01")
        self.gate("advance", "--step", "4.0", "--evidence", "Approved designs")
        self.gate("validate")

        matrix["finalists"] = ["UI02", "UI03", "UI04"]
        self.write_matrix(matrix)
        self.assertIn("G2: prototype or UI matrix changed", self.gate("validate", code=1))


if __name__ == "__main__":
    unittest.main()
