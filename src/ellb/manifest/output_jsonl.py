"""Write JSONL manifest rows for batch outputs."""

import json
import os


def write_manifest_jsonl(manifest_output_filepath, rows):
    """
    Write ``rows`` as UTF-8 JSONL to ``manifest_output_filepath``.

    Creates parent directories when needed.
    """

    parent = os.path.dirname(manifest_output_filepath)

    if parent != "":
        os.makedirs(parent, exist_ok=True)

    handle = open(manifest_output_filepath, "w", encoding="utf-8")

    try:
        for row in rows:
            line = json.dumps(
                row,
                ensure_ascii=False,
                sort_keys=True)
            handle.write(line)
            handle.write("\n")
    finally:
        handle.close()