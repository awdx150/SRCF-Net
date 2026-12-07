"""Compute text-to-image retrieval metrics from complete gallery rankings."""
import argparse
import json
from collections import Counter
from pathlib import Path

CUTOFFS = (1, 5, 10)


def evaluate(lines):
    gallery = None
    hits = [0] * len(CUTOFFS)
    ap_sum = inp_sum = 0.0
    queries = 0
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
            query = record["query_pid"]
            ranking = record["ranked_gallery_pids"]
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(f"line {line_number}: invalid ranking record") from error

        if type(query) not in (int, str) or not isinstance(ranking, list) or not ranking:
            raise ValueError(f"line {line_number}: expected an identity and a gallery list")
        if not all(type(pid) is type(query) for pid in ranking):
            raise ValueError(f"line {line_number}: inconsistent identity types")

        current_gallery = Counter(ranking)
        if gallery is None:
            gallery = current_gallery
        if current_gallery != gallery:
            raise ValueError(f"line {line_number}: gallery identities or counts changed")

        correct_ranks = [rank for rank, pid in enumerate(ranking, start=1) if pid == query]
        if not correct_ranks:
            raise ValueError(f"line {line_number}: the gallery has no matching identity")
        for index, cutoff in enumerate(CUTOFFS):
            hits[index] += correct_ranks[0] <= cutoff
        matches = len(correct_ranks)
        ap_sum += sum(i / rank for i, rank in enumerate(correct_ranks, 1)) / matches
        inp_sum += matches / correct_ranks[-1]
        queries += 1

    if not queries:
        raise ValueError("expected at least one query")
    return {
        "queries": queries,
        **{f"Rank-{k}": 100 * count / queries for k, count in zip(CUTOFFS, hits)},
        "mAP": 100 * ap_sum / queries,
        "mINP": 100 * inp_sum / queries,
    }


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
