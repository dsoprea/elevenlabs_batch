"""Tests for audio_to_transcripts batch handler."""

import json
import os
import unittest.mock as mock

import ellb.batch.audio_to_transcripts as batch_audio_to_transcripts


def test_run_audio_to_transcripts_writes_txt_and_json(tmp_path, monkeypatch):
    input_directory = os.path.join(str(tmp_path), "in")
    output_directory = os.path.join(str(tmp_path), "out")
    os.makedirs(input_directory)
    audio_filepath = os.path.join(input_directory, "clip.mp3")
    open(audio_filepath, "wb").write(b"audio")

    def fake_enumerate(input_directory_path, manifest_input_filepath):
        return [{
            "rel_filepath": "clip.mp3",
            "absolute_filepath": audio_filepath,
        }]

    monkeypatch.setattr(
        "ellb.batch.audio_to_transcripts.manifest_input_list.enumerate_input_files",
        fake_enumerate)

    transcription = {"text": "Hello", "language_code": "en"}

    with mock.patch(
            "ellb.batch.audio_to_transcripts.elevenlabs_transcribe.transcribe_audio_filepath",
            return_value=transcription):
        with mock.patch(
                "ellb.batch.audio_to_transcripts.media_probe.probe_media_file",
                return_value={
                    "mimetype": "audio/mpeg",
                    "codec": "mp3",
                    "size": 5,
                }):
            batch_audio_to_transcripts.run_audio_to_transcripts(
                input_directory,
                output_directory,
                None,
                None,
                None)

    txt_filepath = os.path.join(output_directory, "clip.txt")
    json_filepath = os.path.join(output_directory, "clip.json")

    txt_handle = open(txt_filepath, encoding="utf-8")

    try:
        txt_body = txt_handle.read()
    finally:
        txt_handle.close()

    assert \
        txt_body.strip() == "Hello", \
        "transcript txt should contain API text"

    json_handle = open(json_filepath, encoding="utf-8")

    try:
        payload = json.load(json_handle)
    finally:
        json_handle.close()

    assert \
        payload["language_code"] == "en", \
        "transcript json should preserve language_code"