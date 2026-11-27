"""Tests for path_to_audio batch guardrails."""

import os

import pytest

import ellb.batch.path_to_audio as batch_path_to_audio


def test_run_path_to_audio_raises_when_no_media_files(tmp_path):
    input_directory = os.path.join(str(tmp_path), "in")
    output_directory = os.path.join(str(tmp_path), "out")
    os.makedirs(input_directory)
    os.makedirs(output_directory)

    sidecar_filepath = os.path.join(input_directory, "readme.txt")
    sidecar_handle = open(sidecar_filepath, "w", encoding="utf-8")

    try:
        sidecar_handle.write("not media")
    finally:
        sidecar_handle.close()

    with pytest.raises(ValueError, match="no convertible"):
        batch_path_to_audio.run_path_to_audio(
            str(input_directory),
            str(output_directory),
            None,
            None,
            "audio/mpeg")