# Knowledge Registry

The Registry is the structured fact layer for Inside Coding Agents.

```text
registry/
├── schemas/       JSON Schema 0.1 contracts
├── examples/      Synthetic format fixtures, never research conclusions
├── agents/        Agent profiles and immutable snapshots
├── claims/        Snapshot-bound atomic Claims and Evidence
├── mechanisms/    Cross-Agent design-problem records
└── experiments/   Versioned experiment metadata
```

## Data boundary

- IDs, versions, status, relationships, Claims, and Evidence belong in the Registry.
- Teaching explanations and architecture narratives belong in `curriculum/` and `content/`.
- Executable inputs, traces, and results belong in `labs/`.
- Stable IDs connect all three layers and generate the web views.

Real collections are discovered from conforming files. Adding an Agent, Claim, Mechanism, or Experiment should not require editing product-specific route code.

## Validate

```bash
python3 scripts/validate_registry.py
```

The validator checks JSON Schema, graph references, snapshot and evidence consistency, source commit permalinks, bilingual coverage, fixture and scenario digests, experiment outputs, trace provenance, deterministic fingerprints, and repository-relative Markdown links.

Coverage tier and freshness are separate: Tier B records reviewed, version-pinned
evidence, including snapshots explicitly marked `needs-review` or `stale`. It
does not assert that those observations describe a current product. Historical
snapshots alone do not qualify; Tier A still requires reviewed current evidence.
The weekly freshness gate rejects overdue `current` declarations; only genuine
re-observation can justify updating the observation date or restoring `current`.
