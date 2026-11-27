"""Tests for ellb CLI entrypoint."""

import unittest.mock as mock

import ellb.entrypoint.ellb as ellb_entrypoint


def test_main_path_to_audio_delegates(monkeypatch):
    monkeypatch.setattr(
        ellb_entrypoint,
        "_ensure_ffmpeg_available",
        lambda: None)

    with mock.patch(
            "ellb.entrypoint.ellb.batch_path_to_audio.run_path_to_audio") as run_mock:
        exit_code = ellb_entrypoint.main([
            "path_to_audio",
            "/in",
            "/out",
            "--output-mimetype",
            "audio/wav",
        ])

    assert \
        exit_code == 0, \
        "path_to_audio should exit zero on success"
    run_mock.assert_called_once()
    call_args = run_mock.call_args[0]

    assert \
        call_args[4] == "audio/wav", \
        "output mimetype flag should reach batch handler"


def test_main_audio_to_transcripts_delegates():
    with mock.patch(
            "ellb.entrypoint.ellb.batch_audio_to_transcripts.run_audio_to_transcripts") as run_mock:
        exit_code = ellb_entrypoint.main([
            "audio_to_transcripts",
            "/in",
            "/out",
            "--language-code",
            "eng",
        ])

    assert \
        exit_code == 0, \
        "audio_to_transcripts should exit zero on success"
    run_mock.assert_called_once()
    call_args = run_mock.call_args[0]

    assert \
        call_args[4] == "eng", \
        "language code flag should reach batch handler"