"""Convert benchmark caption annotations into retrieval records."""
import json


def build_manifest(source, subset):
    records = json.load(source)
    if not isinstance(records, list):
        raise ValueError("expected a JSON array of annotations")

    gallery = {}
    queries = []
    for number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"record {number}: expected a JSON object")
        if record.get("split") != subset:
            continue

        image = record.get("file_path", record.get("img_path"))
        identity = record.get("id", record.get("pid"))
        captions = record.get("captions")
        if not isinstance(image, str) or not image.strip():
            raise ValueError(f"record {number}: expected an image path")
        if type(identity) not in (int, str) or identity == "":
            raise ValueError(f"record {number}: expected an identity")
        if not isinstance(captions, list) or not all(
            isinstance(caption, str) and caption.strip() for caption in captions
        ):
            raise ValueError(f"record {number}: expected nonblank caption strings")

        previous = gallery.setdefault(image, identity)
        if previous != identity:
            raise ValueError(f"record {number}: image has conflicting identities")
        queries.extend(
            {"pid": identity, "image_path": image, "caption": caption}
            for caption in captions
        )

    if not gallery or not queries:
        raise ValueError(f"no image-caption pairs found for subset {subset!r}")
    if len({type(identity) for identity in gallery.values()}) > 1:
        raise ValueError("use a consistent identity type across annotations")
    return {
        "gallery": [{"pid": identity, "image_path": image} for image, identity in gallery.items()],
        "queries": queries,
    }
