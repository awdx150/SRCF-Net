"""Prepare a local query and gallery manifest from benchmark annotations."""
import argparse
import json
from pathlib import Path

from datasets.annotations import build_manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annotations", type=Path)
    parser.add_argument("--subset", required=True, help="label in the input annotations")
    args = parser.parse_args()
    try:
        with args.annotations.open(encoding="utf-8-sig") as source:
            manifest = build_manifest(source, args.subset)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
