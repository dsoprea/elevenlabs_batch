"""Tests for ffmpeg stream conversion."""

import unittest.mock as mock

import ellb.media.stream_convert as stream_convert


def test_convert_stream_invokes_ffmpeg():
    mock_process = mock.Mock()
    mock_process.communicate.return_value = (b"out", b"")
    mock_process.returncode = 0
    mock_process.stdin = mock.Mock()

    input_stream = mock.Mock()
    input_stream.read.return_value = b"in"

    output_stream = mock.Mock()

    with mock.patch(
            "ellb.media.stream_convert.subprocess.Popen",
            return_value=mock_process) as popen_mock:
        stream_convert.convert_stream(
            "video/mp4",
            input_stream,
            "audio/mpeg",
            output_stream)

    popen_call = popen_mock.call_args
    command = popen_call[0][0]

    assert \
        command[0] == "ffmpeg", \
        "convert_stream should invoke ffmpeg"
    assert \
        "-vn" in command, \
        "video input should strip video stream"
    assert \
        "libmp3lame" in command, \
        "audio/mpeg output should use libmp3lame"
    output_stream.write.assert_called_once_with(b"out")