import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "context-pilot"
PILOT = runpy.run_path(str(ROOT / "pilot.py"))


class ContextPilot(unittest.TestCase):
    def test_frozen_cohort(self):
        rows = [json.loads(line) for line in (ROOT / "pilot.jsonl").read_text().splitlines()]
        grade = PILOT["grade"]
        results = list(grade(rows))
        for arm, tokens, ms in zip(PILOT["ARMS"], [1004, 476, 489], [10557, 1716, 1831]):
            group = [r for r in results if r[1] == arm]
            self.assertEqual([sum(r[i] for r in group) for i in (2, 4, 5)], [2, tokens, ms])
        with self.assertRaises(ValueError):
            list(grade(rows[:-1]))
        rows[0]["raw"] = '{"answer":["rail"],"sources":[]}'
        self.assertFalse(next(grade(rows))[2])
