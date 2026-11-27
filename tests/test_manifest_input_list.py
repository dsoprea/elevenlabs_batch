"""Tests for manifest input listing."""

import json
import os

import ellb.manifest.input_list as manifest_input_list


def test_load_manifest_jsonl_rel_filepaths(tmp_path):
    manifest_filepath = os.path.join(str(tmp_path), "inputs.jsonl")

    handle = open(manifest_filepath, "w", encoding="utf-8")

    try:
        handle.write(json.dumps({"rel_filepath": "a.mp4"}) + "\n")
        handle.write(json.dumps({"rel_filepath": "nested/b.mkv"}) + "\n")
    finally:
        handle.close()

    relative_filepaths = manifest_input_list.load_manifest_rel_filepaths(manifest_filepath)

    assert \
        relative_filepaths == ["a.mp4", "nested/b.mkv"], \
        "JSONL rows should yield rel_filepath values in order"


def test_load_manifest_flat_list_rel_filepaths(tmp_path):
    manifest_filepath = os.path.join(str(tmp_path), "inputs.txt")

    handle = open(manifest_filepath, "w", encoding="utf-8")

    try:
        handle.write("first.wav\n")
        handle.write("subdir/second.wav\n")
    finally:
        handle.close()

    relative_filepaths = manifest_input_list.load_manifest_rel_filepaths(manifest_filepath)

    assert \
        relative_filepaths == ["first.wav", "subdir/second.wav"], \
        "plain lines should be treated as relative paths"


def test_resolve_input_file_records_missing_file_raises(tmp_path):
    input_directory = str(tmp_path)

    try:
        manifest_input_list.resolve_input_file_records(input_directory, ["missing.mp4"])
        raised = False
    except FileNotFoundError:
        raised = True

    assert \
        raised, \
        "missing manifest rel_filepath should raise FileNotFoundError"


def test_scan_input_directory_for_files_recursive(tmp_path):
    input_directory = str(tmp_path)
    nested = os.path.join(input_directory, "nested")
    os.makedirs(nested)
    file_a = os.path.join(input_directory, "z.bin")
    file_b = os.path.join(input_directory, "a.bin")
    nested_file = os.path.join(nested, "inner.bin")

    open(file_a, "wb").close()
    open(file_b, "wb").close()
    open(nested_file, "wb").close()

    relative_filepaths = manifest_input_list.scan_input_directory_for_files(input_directory)

    assert \
        relative_filepaths == ["a.bin", "nested/inner.bin", "z.bin"], \
        "scan should list all files with relative paths, sorted"