# Instance-Referenced Matching for Candidate-Aware Text-to-Image Person Retrieval

Public utilities for SRCF-Net. This release includes tools for checking benchmark annotations and computing retrieval metrics from exported rankings.

## Usage

### Requirements

Python 3.9 or later. The tools use the Python standard library.

### Prepare Datasets

- [CUHK-PEDES](https://github.com/ShuangLI59/Person-Search-with-Natural-Language-Description#data-preparation)
- [ICFG-PEDES](https://github.com/zifyloo/SSAN)
- [RSTPReid](https://github.com/NjtechCVLab/RSTPReid-Dataset)

Use the annotation JSON from the corresponding dataset release. The expected annotation filenames are shown below. The annotation checker reads the JSON directly and does not need the image files.

```text
datasets/
├── CUHK-PEDES/reid_raw.json
├── ICFG-PEDES/ICFG_PEDES.json
└── RSTPReid/data_captions.json
```

### Evaluation Tools

```sh
python tools/audit_splits.py --dataset CUHK-PEDES datasets/CUHK-PEDES/reid_raw.json
python tools/evaluate_rankings.py rankings.jsonl
```

The first command summarizes dataset annotations. The second reports Rank-1, Rank-5, Rank-10, mAP, and mINP from complete gallery rankings. See the [input formats and metric definitions](docs/evaluation.md).
