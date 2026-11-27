"""Convert binary streams between media MIME types using ffmpeg."""

import logging
import mimetypes
import subprocess

import ellb.media.mimetype_map as mimetype_map

_LOGGER = logging.getLogger(__name__)


def convert_stream(input_mimetype, input_stream, output_mimetype, output_stream):
    """
    Read ``input_stream`` and write converted media to ``output_stream``.

    Uses ffmpeg with stdin/stdout pipes. Raises RuntimeError when ffmpeg exits
    non-zero.
    """

    strip_video = input_mimetype.startswith("video/")

    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", "pipe:0"]
    output_args = mimetype_map.build_ffmpeg_output_args(output_mimetype, strip_video)
    command.extend(output_args)

    process = subprocess.Popen(
        command,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE)

    try:
        input_bytes = input_stream.read()
        stdout_bytes, stderr_bytes = process.communicate(input=input_bytes)
    finally:
        if process.stdin is not None:
            process.stdin.close()

    if process.returncode != 0:
        stderr_text = stderr_bytes.decode("utf-8", errors="replace")
        message = "ffmpeg failed (exit {code}): {detail}".format(
            code=process.returncode,
            detail=stderr_text.strip())
        _LOGGER.debug(message)
        raise RuntimeError(message)

    output_stream.write(stdout_bytes)


def guess_input_mimetype(input_filepath):
    """
    Guess the MIME type of a file path for ffmpeg demuxing.
    """

    guessed, _encoding = mimetypes.guess_type(input_filepath)

    if guessed is not None:
        return guessed

    return "application/octet-stream"