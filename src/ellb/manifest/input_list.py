"""Load relative file paths from manifest files or directory scans."""

import json
import os

import ellb.manifest.rel_path as manifest_rel_path


def scan_input_directory_for_files(input_directory_path):
    """
    Return sorted relative file paths for every file under ``input_directory_path``.

    Walks the tree recursively.
    """

    if not os.path.isdir(input_directory_path):
        message = "input directory does not exist: {path}".format(
            path=input_directory_path)
        raise FileNotFoundError(message)

    relative_filepaths = []

    for directory_path, _dirnames, filenames in os.walk(input_directory_path):
        sorted_names = sorted(filenames)

        for name in sorted_names:
            absolute_filepath = os.path.join(directory_path, name)
            relative_filepath = os.path.relpath(absolute_filepath, input_directory_path)
            relative_filepaths.append(relative_filepath)

    relative_filepaths.sort()

    return relative_filepaths


def load_manifest_rel_filepaths(manifest_input_filepath):
    """
    Read a manifest and return relative file paths to process.

    JSONL mode applies when every non-empty line is a JSON object with a
    ``rel_filepath`` key. Otherwise each non-empty line is a relative path.
    """

    handle = open(manifest_input_filepath, encoding="utf-8")

    try:
        lines = handle.readlines()
    finally:
        handle.close()

    nonempty_lines = []

    for line in lines:
        stripped = line.strip()

        if stripped != "":
            nonempty_lines.append(stripped)

    if len(nonempty_lines) < 1:
        return []

    # Detect JSONL rows that carry rel_filepath.

    jsonl_mode = True

    for line in nonempty_lines:
        try:
            parsed = json.loads(line)
        except json.JSONDecodeError:
            jsonl_mode = False
            break

        if not isinstance(parsed, dict):
            jsonl_mode = False
            break

        try:
            _unused = parsed["rel_filepath"]
        except KeyError:
            jsonl_mode = False
            break

    if jsonl_mode:
        relative_filepaths = []

        for line in nonempty_lines:
            parsed = json.loads(line)
            relative_filepaths.append(str(parsed["rel_filepath"]))

        return relative_filepaths

    return list(nonempty_lines)


def resolve_input_file_records(input_directory_path, relative_filepaths):
    """
    Join relative paths under ``input_directory_path`` and validate each file exists.
    """

    records = []

    for relative_filepath in relative_filepaths:
        normalized_rel, absolute_filepath = \
            manifest_rel_path.resolve_abs_filepath_under_directory(
                input_directory_path,
                relative_filepath)

        if not os.path.isfile(absolute_filepath):
            message = "input file missing: {path}".format(path=absolute_filepath)
            raise FileNotFoundError(message)

        records.append({
            "rel_filepath": normalized_rel,
            "absolute_filepath": absolute_filepath})

    return records


def enumerate_input_files(input_directory_path, manifest_input_filepath):
    """
    Return input file records using an optional manifest or directory scan.

    Each record has ``rel_filepath`` and ``absolute_filepath``.
    """

    if manifest_input_filepath is not None and manifest_input_filepath.strip() != "":
        relative_filepaths = load_manifest_rel_filepaths(manifest_input_filepath)
    else:
        relative_filepaths = scan_input_directory_for_files(input_directory_path)

    return resolve_input_file_records(input_directory_path, relative_filepaths)