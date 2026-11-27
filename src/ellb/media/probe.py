"""Probe media files with ffprobe."""

import json
import mimetypes
import os
import subprocess


def probe_media_file(media_filepath):
    """
    Return metadata dict with mimetype, codec, and size for a media file.
    """

    command = [
        "ffprobe",
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_streams",
        "-show_format",
        media_filepath]

    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False)

    if completed.returncode != 0:
        stderr_text = completed.stderr.strip()
        message = "ffprobe failed for {path}: {detail}".format(
            path=media_filepath,
            detail=stderr_text)
        raise RuntimeError(message)

    payload = json.loads(completed.stdout)
    codec_name = _pick_audio_codec_name(payload)
    guessed, _encoding = mimetypes.guess_type(media_filepath)

    if guessed is None:
        guessed = "application/octet-stream"

    size_bytes = os.path.getsize(media_filepath)

    return {
        "mimetype": guessed,
        "codec": codec_name,
        "size": size_bytes}


def _pick_audio_codec_name(ffprobe_payload):
    """
    Choose the first audio stream codec name from an ffprobe JSON payload.
    """

    streams = ffprobe_payload.get("streams")

    if not isinstance(streams, list):
        return ""

    for stream in streams:
        if not isinstance(stream, dict):
            continue

        try:
            codec_type = stream["codec_type"]
        except KeyError:
            continue

        if codec_type != "audio":
            continue

        try:
            return stream["codec_name"]
        except KeyError:
            return ""

    return ""