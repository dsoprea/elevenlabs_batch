"""Tests for ffprobe metadata."""

import json
import os
import unittest.mock as mock

import ellb.media.probe as media_probe


def test_probe_media_file_parses_audio_codec(tmp_path):
    media_filepath = os.path.join(str(tmp_path), "sample.mp3")
    open(media_filepath, "wb").write(b"0000")

    ffprobe_payload = {
        "streams": [
            {
                "codec_type": "audio",
                "codec_name": "mp3",
            },
        ],
        "format": {},
    }

    completed = mock.Mock()
    completed.returncode = 0
    completed.stdout = json.dumps(ffprobe_payload)
    completed.stderr = ""

    with mock.patch(
            "ellb.media.probe.subprocess.run",
            return_value=completed):
        row = media_probe.probe_media_file(media_filepath)

    assert \
        row["codec"] == "mp3", \
        "probe should read audio codec_name"
    assert \
        row["size"] == 4, \
        "probe should report file size in bytes"