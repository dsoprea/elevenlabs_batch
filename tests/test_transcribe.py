"""Tests for ElevenLabs transcription wiring."""

import unittest.mock as mock

import ellb.config.settings as settings
import ellb.elevenlabs.transcribe as elevenlabs_transcribe


def test_transcribe_uses_scribe_v3_model_id():
    mock_client = mock.Mock()
    mock_speech = mock.Mock()
    mock_client.speech_to_text = mock_speech
    mock_speech.convert.return_value = {"text": "ok"}

    audio_filepath = "/tmp/sample.mp3"

    with mock.patch(
            "ellb.elevenlabs.transcribe.build_elevenlabs_client",
            return_value=mock_client):
        with mock.patch("builtins.open", mock.mock_open(read_data=b"audio")):
            elevenlabs_transcribe.transcribe_audio_filepath(audio_filepath, None)

    kwargs = mock_speech.convert.call_args.kwargs

    assert \
        kwargs["model_id"] == settings.SPEECH_TO_TEXT_MODEL_ID, \
        "transcription should use Scribe v3 model_id"
    assert \
        kwargs["model_id"] == "scribe_v3", \
        "SPEECH_TO_TEXT_MODEL_ID should be scribe_v3"