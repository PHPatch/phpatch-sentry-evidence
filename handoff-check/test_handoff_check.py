import json
import tempfile
import unittest
from pathlib import Path

import handoff_check as h


def levels(run):
    return [level for level, _ in h.check_run(run)]


class Check(unittest.TestCase):
    def test_everything_dropped_fails(self):
        self.assertEqual(levels({"handoff.found": 4, "handoff.sent": 0}), ["fail"])

    def test_nothing_found_is_fine(self):
        self.assertEqual(levels({"handoff.found": 0, "handoff.sent": 0}), [])

    def test_all_sent_is_fine(self):
        self.assertEqual(levels({"handoff.found": 3, "handoff.sent": 3}), [])

    def test_some_dropped_warns(self):
        self.assertEqual(levels({"handoff.found": 12, "handoff.sent": 5}), ["warn"])

    def test_missing_counts_are_unknown_not_ok(self):
        self.assertEqual(levels({}), ["unknown"])
        self.assertEqual(levels({"handoff.found": 3}), ["unknown"])

    def test_impossible_counts_fail(self):
        self.assertEqual(levels({"handoff.found": 1, "handoff.sent": 2}), ["fail"])

    def test_review_without_verdict_warns(self):
        run = {"handoff.found": 1, "handoff.sent": 1,
               "spans": [{"name": "review 1", "outcome": "turn_limit"}, {"name": "review 2", "outcome": "verdict"}]}
        self.assertEqual(levels(run), ["warn"])

    def test_counts_are_read_from_span_attributes(self):
        self.assertEqual(levels({"attributes": {"handoff.found": 2, "handoff.sent": 0}}), ["fail"])
        self.assertEqual(levels({"data": {"handoff.found": 2, "handoff.sent": 0}}), ["fail"])

    def test_record_handoff_on_both_span_kinds(self):
        class New:
            def __init__(self): self.d = {}
            def set_attribute(self, k, v): self.d[k] = v

        class Old:
            def __init__(self): self.d = {}
            def set_data(self, k, v): self.d[k] = v
        for span in (New(), Old()):
            h.record_handoff(span, 5, 2)
            self.assertEqual(span.d, {"handoff.found": 5, "handoff.sent": 2, "handoff.dropped": 3})

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            bad, part = Path(d, "bad.json"), Path(d, "part.json")
            bad.write_text(json.dumps({"handoff.found": 1, "handoff.sent": 0}))
            part.write_text(json.dumps({"handoff.found": 2, "handoff.sent": 1}))
            self.assertEqual(h.main([str(bad)]), 1)
            self.assertEqual(h.main([str(part)]), 0)
            self.assertEqual(h.main(["--strict", str(part)]), 1)


if __name__ == "__main__":
    unittest.main()
