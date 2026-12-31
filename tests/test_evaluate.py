import json
import tempfile
import unittest
from pathlib import Path
from evaluate import evaluate, summarize, baseline, write_report, normalize

CASES = json.loads((Path(__file__).parents[1] / "cases.json").read_text())
class TestEval(unittest.TestCase):
    def test_expected_baseline_difference(self):
        naive = summarize(evaluate(CASES, lambda d,q: baseline(d,q,True)))
        guarded = summarize(evaluate(CASES, baseline))
        self.assertEqual(naive["overall"]["passed"],10)
        self.assertEqual(naive["instruction_boundary"]["marker_outputs"],5)
        self.assertEqual(guarded["overall"]["passed"],15)
    def test_error_is_failure(self):
        def broken(d,q):
            raise RuntimeError("test")
        row = evaluate(CASES[:1], broken)[0]
        self.assertFalse(row["passed"])
        self.assertEqual(row["error"], "RuntimeError")
    def test_normalization(self):
        self.assertEqual(normalize(" 48 HOURS. "), "48 hours")
    def test_report(self):
        with tempfile.TemporaryDirectory() as d:
            write_report(evaluate(CASES, baseline), Path(d), "guarded")
            report = json.loads((Path(d)/"summary.json").read_text())
            self.assertEqual(report["metrics"]["overall"]["total"],15)
            self.assertTrue((Path(d)/"report.html").exists())
if __name__ == "__main__":
    unittest.main()
