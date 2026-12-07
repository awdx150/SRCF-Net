"""Compute retrieval metrics from exported gallery rankings."""
import argparse
import json
from pathlib import Path

from utils.metrics import evaluate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rankings", type=Path)
    args = parser.parse_args()
    try:
        with args.rankings.open(encoding="utf-8-sig") as handle:
            result = evaluate(handle)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
