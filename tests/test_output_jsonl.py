"""Tests for JSONL manifest output."""

import json
import os

import ellb.manifest.output_jsonl as manifest_output_jsonl


def test_write_manifest_jsonl(tmp_path):
    manifest_filepath = os.path.join(str(tmp_path), "out", "manifest.jsonl")
    rows = [
        {"rel_filepath": "a.mp3", "size": 10},
        {"rel_filepath": "nested/b.mp3", "codec": "mp3"},
    ]

    manifest_output_jsonl.write_manifest_jsonl(manifest_filepath, rows)

    handle = open(manifest_filepath, encoding="utf-8")

    try:
        lines = handle.readlines()
    finally:
        handle.close()

    assert \
        len(lines) == 2, \
        "manifest should have one JSONL line per row"
    first = json.loads(lines[0])

    assert \
        first["rel_filepath"] == "a.mp3", \
        "JSONL line should preserve row fields"