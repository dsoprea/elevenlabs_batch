"""Environment-backed settings for ellb."""

import os

ELEVENLABS_API_KEY_ENV = "ELEVENLABS_API_KEY"
SPEECH_TO_TEXT_MODEL_ID = "scribe_v3"
DEFAULT_PATH_TO_AUDIO_OUTPUT_MIMETYPE = "audio/mpeg"


def get_elevenlabs_api_key():
    """
    Return the ElevenLabs API key from the process environment.

    Raises ValueError when the key is missing or empty.
    """

    raw = os.environ.get(ELEVENLABS_API_KEY_ENV)

    if raw is None or raw.strip() == "":
        message = \
            "{env} must be set in the environment".format(env=ELEVENLABS_API_KEY_ENV)
        raise ValueError(message)

    return raw.strip()