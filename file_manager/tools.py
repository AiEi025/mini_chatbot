import json
from pathlib import Path


def collection(
    collection_name: str | Path,
    dest: str | Path,
    thread_id: str,
) -> None:

    collection_path = Path(collection_name)
    dest_path = Path(dest)

    collection_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if collection_path.exists():
        try:
            with open(collection_path, "r", encoding="utf-8") as r:
                data = json.load(r)

            if not isinstance(data, dict):
                data = {}

        except json.JSONDecodeError:
            data = {}
    else:
        data = {}

    file_name = dest_path.name

    data.setdefault(thread_id, [])

    if file_name not in data[thread_id]:
        data[thread_id].append(file_name)

    temp_path = collection_path.with_suffix(
        collection_path.suffix + ".tmp"
    )

    with open(temp_path, "w", encoding="utf-8") as w:
        json.dump(
            data,
            w,
            ensure_ascii=False,
            indent=2
        )

    temp_path.replace(collection_path)