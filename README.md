# Instance-Referenced Matching for Candidate-Aware Text-to-Image Person Retrieval

Public utilities for SRCF-Net. This release includes scripts for preparing query and gallery manifests and evaluating exported rankings.

## Usage

### Requirements

Python 3.9 or later. The tools use the Python standard library.

### Prepare Datasets

- [CUHK-PEDES](https://github.com/ShuangLI59/Person-Search-with-Natural-Language-Description#data-preparation)
- [ICFG-PEDES](https://github.com/zifyloo/SSAN)
- [RSTPReid](https://github.com/NjtechCVLab/RSTPReid-Dataset)

Use the annotation JSON from the corresponding dataset release. The expected annotation filenames are shown below. The preparation script reads the annotation JSON directly.

```text
datasets/
├── CUHK-PEDES/reid_raw.json
├── ICFG-PEDES/ICFG_PEDES.json
└── RSTPReid/data_captions.json
```

### Data Preparation

Export one gallery entry per image and one query entry per caption. Set `--subset` to the label in the annotation file for the records you want to export.

```sh
python prepare_data.py datasets/CUHK-PEDES/reid_raw.json --subset test > manifest.json
```

### Evaluation

Compute Rank-1, Rank-5, Rank-10, mAP, and mINP from the rankings exported by your retrieval system.

```sh
python evaluate.py rankings.jsonl
```

See the [input and output formats](docs/evaluation.md).
