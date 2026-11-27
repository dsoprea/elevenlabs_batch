"""Tests for MIME type mapping."""

import pytest

import ellb.media.mimetype_map as mimetype_map


def test_get_output_extension_mp3():
    extension = mimetype_map.get_output_extension("audio/mpeg")

    assert \
        extension == ".mp3", \
        "audio/mpeg should map to .mp3 extension"


def test_get_output_extension_unsupported():
    try:
        mimetype_map.get_output_extension("audio/unknown")
        raised = False
    except ValueError:
        raised = True

    assert \
        raised, \
        "unknown output mimetype should raise ValueError"


def test_build_ffmpeg_output_args_includes_vn_for_video_strip():
    args = mimetype_map.build_ffmpeg_output_args("audio/mpeg", True)

    assert \
        "-vn" in args, \
        "video strip should pass -vn to ffmpeg"