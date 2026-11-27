"""Tests for media input filtering."""

import ellb.media.input_filter as media_input_filter


def test_is_convertible_media_filepath_video():
    accepted = media_input_filter.is_convertible_media_filepath("clip.mp4")

    assert \
        accepted, \
        "video/mp4 paths should be convertible"


def test_is_convertible_media_filepath_json():
    accepted = media_input_filter.is_convertible_media_filepath("metadata.json")

    assert \
        not accepted, \
        "JSON sidecar files should not be treated as media"