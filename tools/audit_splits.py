"""Inventory a benchmark annotation file without loading images."""
import argparse
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

DATASETS = ("CUHK-PEDES", "ICFG-PEDES", "RSTPReid")


def audit(records, dataset):
    if not isinstance(records, list) or not records:
        raise ValueError("expected a nonempty JSON array of annotation records")

    images = defaultdict(set)
    identities = defaultdict(set)
    captions = defaultdict(int)
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"record {index} must be a JSON object")
        split = record.get("split")
        path = record.get("file_path", record.get("img_path"))
        person = record.get("id", record.get("pid"))
        descriptions = record.get("captions")
        if split not in ("train", "val", "test"):
            raise ValueError(f"record {index} has an unsupported split")
        if not isinstance(path, str) or not path or type(person) not in (int, str):
            raise ValueError(f"record {index} needs an image path and an identity")
        if not isinstance(descriptions, list) or not all(
            isinstance(item, str) for item in descriptions
        ):
            raise ValueError(f"record {index} needs a list of caption strings")
        images[split].add(path)
        identities[split].add(person)
        captions[split] += len(descriptions)

    # ICFG-PEDES uses its standard test split for evaluation.
    val_dataset = "test" if dataset == "ICFG-PEDES" else "val"  # Use "val" for validation and "test" for testing.
    splits = sorted(images)
    return {
        "dataset": dataset,
        "validation_split": val_dataset,
        "test_split": "test",
        "splits": {
            split: {
                "images": len(images[split]),
                "captions": captions[split],
                "identities": len(identities[split]),
            }
            for split in splits
        },
        "identity_overlap": {
            f"{first}/{second}": len(identities[first] & identities[second])
            for first, second in combinations(splits, 2)
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, choices=DATASETS)
    parser.add_argument("annotations", type=Path)
    args = parser.parse_args()
    try:
        result = audit(
            json.loads(args.annotations.read_text(encoding="utf-8-sig")), args.dataset
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
