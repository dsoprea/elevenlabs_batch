"""Map MIME types to ffmpeg formats and file extensions."""

OUTPUT_MIMETYPE_TO_EXTENSION = {
    "audio/mpeg": ".mp3",
    "audio/mp4": ".m4a",
    "audio/x-m4a": ".m4a",
    "audio/wav": ".wav",
    "audio/x-wav": ".wav",
}

OUTPUT_MIMETYPE_TO_FFMPEG = {
    "audio/mpeg": ("mp3", ["-c:a", "libmp3lame", "-q:a", "2"]),
    "audio/mp4": ("ipod", ["-c:a", "aac", "-b:a", "192k"]),
    "audio/x-m4a": ("ipod", ["-c:a", "aac", "-b:a", "192k"]),
    "audio/wav": ("wav", ["-c:a", "pcm_s16le"]),
    "audio/x-wav": ("wav", ["-c:a", "pcm_s16le"]),
}


def get_output_extension(output_mimetype):
    """
    Return the file extension for ``output_mimetype``.

    Raises ValueError when the mimetype is not supported.
    """

    try:
        extension = OUTPUT_MIMETYPE_TO_EXTENSION[output_mimetype]
    except KeyError:
        message = "unsupported output mimetype: {mimetype}".format(
            mimetype=output_mimetype)
        raise ValueError(message)

    return extension


def build_ffmpeg_output_args(output_mimetype, strip_video):
    """
    Build ffmpeg output format arguments for ``output_mimetype``.

    When ``strip_video`` is true, ``-vn`` is included to drop video streams.
    """

    try:
        container_format, codec_args = OUTPUT_MIMETYPE_TO_FFMPEG[output_mimetype]
    except KeyError:
        message = "unsupported output mimetype: {mimetype}".format(
            mimetype=output_mimetype)
        raise ValueError(message)

    args = ["-f", container_format]

    if strip_video:
        args.append("-vn")

    for element in codec_args:
        args.append(element)

    args.extend(["pipe:1"])

    return args