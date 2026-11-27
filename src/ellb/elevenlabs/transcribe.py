"""Transcribe local audio via ElevenLabs Speech-to-Text."""

import elevenlabs

import ellb.config.settings as settings


def build_elevenlabs_client():
    """
    Construct an ElevenLabs SDK client using ``ELEVENLABS_API_KEY``.
    """

    api_key = settings.get_elevenlabs_api_key()
    client = elevenlabs.ElevenLabs(api_key=api_key)

    return client


def transcribe_audio_filepath(audio_filepath, language_code):
    """
    Transcribe ``audio_filepath`` with ElevenLabs Scribe v3 and return the response object.
    """

    client = build_elevenlabs_client()
    model_id = settings.SPEECH_TO_TEXT_MODEL_ID
    audio_handle = open(audio_filepath, "rb")

    try:
        if language_code is not None and language_code.strip() != "":
            transcription = client.speech_to_text.convert(
                file=audio_handle,
                model_id=model_id,
                language_code=language_code.strip())
        else:
            transcription = client.speech_to_text.convert(
                file=audio_handle,
                model_id=model_id)
    finally:
        audio_handle.close()

    return transcription