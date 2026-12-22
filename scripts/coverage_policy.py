"""Select the snapshot evidence eligible for an agent's coverage tier."""


def coverage_snapshot_ids(agent: dict) -> set[str]:
    # Tier B describes version-pinned evidence depth, not product freshness.
    # Tier A continues to require current, reproduced evidence.
    states = {"current", "needs-review", "stale"} if agent.get("coverage_tier") == "B" else {"current"}
    return {
        snapshot["id"]
        for snapshot in agent.get("snapshots", [])
        if snapshot.get("freshness") in states
    }
