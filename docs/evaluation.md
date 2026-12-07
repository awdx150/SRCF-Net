# Data preparation and evaluation

## Query and gallery manifest

Pass a JSON array of annotation records to `prepare_data.py`. Each record uses `file_path` (or `img_path`) for the image path, `id` (or `pid`) for the identity, and `captions` for the caption strings. The script writes a JSON object with a `gallery` array of image paths and identities and a `queries` array of captions with their source image paths and identities. It preserves the annotation order.

## Retrieval metrics

Pass a UTF-8 JSON Lines file containing one object per query. Each object supplies the query identity and the ordered gallery identities from the complete ranking. A gallery can contain multiple images of the same identity. Identity values must use a consistent JSON type. Every query must have at least one correct image in the gallery. Supply the same gallery for each query, in that query's ranked order.

```json
{"query_pid": 8, "ranked_gallery_pids": [2, 8, 5, 8]}
```

Rank-k is the fraction of queries with a correct identity among the first k images. Average precision averages precision at the ranks occupied by correct images, and inverse negative penalty divides the number of correct images by the rank of the last correct image. The tool averages these measures over all queries and reports percentages. Top-k-only exports cannot recover full-gallery mAP or mINP.
