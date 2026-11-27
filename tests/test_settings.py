"""Tests for configuration settings."""

import ellb.config.settings as settings


def test_get_elevenlabs_api_key_missing(monkeypatch):
    monkeypatch.delenv(settings.ELEVENLABS_API_KEY_ENV, raising=False)

    try:
        settings.get_elevenlabs_api_key()
        raised = False
    except ValueError:
        raised = True

    assert \
        raised, \
        "missing ELEVENLABS_API_KEY should raise ValueError"


def test_get_elevenlabs_api_key_present(monkeypatch):
    monkeypatch.setenv(settings.ELEVENLABS_API_KEY_ENV, " test-key ")

    value = settings.get_elevenlabs_api_key()

    assert \
        value == "test-key", \
        "API key should be stripped of surrounding whitespace"