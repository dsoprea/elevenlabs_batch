"""Relative filepath helpers under input and output directory roots."""

import os


def normalize_rel_filepath(rel_filepath):
    """
    Normalize a relative filepath and reject absolute paths and ``..`` escapes.
    """

    normalized = os.path.normpath(rel_filepath)

    if os.path.isabs(normalized):
        message = "rel_filepath must be relative: {path}".format(path=rel_filepath)
        raise ValueError(message)

    parts = normalized.split(os.sep)

    for part in parts:
        if part == "..":
            message = "rel_filepath must not contain .. segments: {path}".format(
                path=rel_filepath)
            raise ValueError(message)

    return normalized


def resolve_abs_filepath_under_directory(directory_path, rel_filepath):
    """
    Return ``(normalized_rel_filepath, absolute_filepath)`` under ``directory_path``.
    """

    normalized_rel = normalize_rel_filepath(rel_filepath)
    absolute_filepath = os.path.abspath(
        os.path.join(directory_path, normalized_rel))
    directory_abs = os.path.abspath(directory_path)
    directory_prefix = "{0}{1}".format(directory_abs, os.sep)

    if not absolute_filepath.startswith(directory_prefix):
        message = "rel_filepath escapes directory {root}: {rel}".format(
            root=directory_path,
            rel=rel_filepath)
        raise ValueError(message)

    return normalized_rel, absolute_filepath


def build_output_rel_filepath(input_rel_filepath, new_extension):
    """
    Replace the input extension while preserving nested relative directories.
    """

    normalized_rel = normalize_rel_filepath(input_rel_filepath)
    parent_directory = os.path.dirname(normalized_rel)
    base_name = os.path.basename(normalized_rel)
    stem, _input_extension = os.path.splitext(base_name)
    new_base = "{stem}{extension}".format(stem=stem, extension=new_extension)

    if parent_directory == "" or parent_directory == ".":
        return new_base

    return os.path.join(parent_directory, new_base)


def ensure_parent_directories_for_filepath(filepath):
    """
    Create parent directories for ``filepath`` when the path has a directory part.
    """

    parent_directory = os.path.dirname(filepath)

    if parent_directory != "":
        os.makedirs(parent_directory, exist_ok=True)