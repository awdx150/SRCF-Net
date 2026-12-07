# SRCF-Net

Research utilities for SRCF-Net, a text-based person retrieval method that uses instance-specific references and candidate-dependent evidence to refine a shortlist.

## Release contents

This release provides standalone utilities for inspecting benchmark annotations and calculating retrieval metrics from exported rankings. The scripts run with Python 3.9+ and use only the standard library. Model, training, reranking implementation, weights, and benchmark files are outside the scope of this release.

| Path | Purpose |
| --- | --- |
| `tools/audit_splits.py` | Count images, captions, and identities by split and check for identity overlap. |
| `tools/evaluate_rankings.py` | Compute Rank-1, Rank-5, Rank-10, mAP, and mINP from complete rankings. |
| `docs/evaluation.md` | Input formats, split conventions, and metric definitions. |

## Quick start

Obtain CUHK-PEDES, ICFG-PEDES, or RSTPReid through their respective benchmark releases. Use the benchmark's annotation file for the first command and supply your own exported rankings for the second.

```sh
python tools/audit_splits.py --dataset CUHK-PEDES annotations.json
python tools/evaluate_rankings.py rankings.jsonl
```

See the [evaluation guide](docs/evaluation.md) for supported schemas and split selection.
