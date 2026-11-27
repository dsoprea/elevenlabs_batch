"""Tests for relative path helpers."""

import os

import ellb.manifest.rel_path as manifest_rel_path


def test_build_output_rel_filepath_preserves_subdirectory():
    output_rel = manifest_rel_path.build_output_rel_filepath(
        "episodes/clip.mp4",
        ".mp3")

    assert \
        output_rel == os.path.join("episodes", "clip.mp3"), \
        "output rel path should keep parent directory segments"


def test_normalize_rel_filepath_rejects_parent_escape():
    try:
        manifest_rel_path.normalize_rel_filepath("../secret.mp4")
        raised = False
    except ValueError:
        raised = True

    assert \
        raised, \
        "rel_filepath with .. should be rejected"