import unittest

from scripts.coverage_policy import coverage_snapshot_ids


class CoveragePolicyTests(unittest.TestCase):
    def agent(self, tier):
        return {
            "coverage_tier": tier,
            "snapshots": [
                {"id": state, "freshness": state}
                for state in ("current", "needs-review", "stale", "historical")
            ],
        }

    def test_tier_b_preserves_reviewed_version_pinned_evidence(self):
        self.assertEqual(coverage_snapshot_ids(self.agent("B")), {"current", "needs-review", "stale"})

    def test_tier_a_still_requires_current_evidence(self):
        self.assertEqual(coverage_snapshot_ids(self.agent("A")), {"current"})

    def test_historical_only_does_not_qualify_for_tier_b(self):
        self.assertEqual(coverage_snapshot_ids({
            "coverage_tier": "B",
            "snapshots": [{"id": "old", "freshness": "historical"}],
        }), set())
