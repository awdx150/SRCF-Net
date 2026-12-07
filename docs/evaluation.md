# Evaluation utilities

## Benchmark splits

| Benchmark | Checkpoint selection | Final evaluation |
| --- | --- | --- |
| CUHK-PEDES | `val` | `test` |
| ICFG-PEDES | `test` (standard evaluation split) | `test` |
| RSTPReid | `val` | `test` |

## Annotation audit

Pass a JSON array of annotation records. Supply `split`, `file_path` (or `img_path`), `id` (or `pid`), and `captions` in each record. The script counts unique image paths per split and flags identities appearing in multiple splits.

```json
[
  {"split": "val", "file_path": "images/example.jpg", "id": 1, "captions": ["An example caption."]}
]
```

## Retrieval metrics

Pass a UTF-8 JSON Lines file containing one object per query. Each object supplies the query identity and the ordered gallery identities from the complete ranking. A gallery can contain multiple images of the same identity. Identity values must use a consistent JSON type. Every query must have at least one correct image in the gallery. Supply the same gallery for each query, in that query's ranked order.

```json
{"query_pid": 8, "ranked_gallery_pids": [2, 8, 5, 8]}
```

Rank-k is the fraction of queries with a correct identity among the first k images. Average precision averages precision at the ranks occupied by correct images, and inverse negative penalty divides the number of correct images by the rank of the last correct image. The tool averages these measures over all queries and reports percentages. Top-k-only exports cannot recover full-gallery mAP or mINP.
