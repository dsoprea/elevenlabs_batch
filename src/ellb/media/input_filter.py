"""Filter input files by media kind."""

import ellb.media.stream_convert as stream_convert


def is_convertible_media_filepath(media_filepath):
    """
    Return True when ``media_filepath`` looks like video or audio suitable for conversion.
    """

    mimetype = stream_convert.guess_input_mimetype(media_filepath)

    if mimetype.startswith("video/"):
        return True

    if mimetype.startswith("audio/"):
        return True

    return False