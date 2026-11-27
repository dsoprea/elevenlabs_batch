"""``ellb`` batch media CLI."""

import argparse
import shutil
import sys

import ellb.batch.audio_to_transcripts as batch_audio_to_transcripts
import ellb.batch.path_to_audio as batch_path_to_audio


def _build_argument_parser():
    """
    Build the root argparse parser with ``path_to_audio`` and ``audio_to_transcripts``.
    """

    parser = argparse.ArgumentParser(
        description="Batch convert media to audio and transcribe with ElevenLabs.")
    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    path_to_audio_parser = subparsers.add_parser(
        "path_to_audio",
        help="Convert files in an input directory to audio in an output directory.")
    path_to_audio_parser.add_argument(
        "input_directory_path",
        help="Directory containing source media files.")
    path_to_audio_parser.add_argument(
        "output_directory_path",
        help="Directory that receives converted audio files.")
    path_to_audio_parser.add_argument(
        "--manifest-input-filepath",
        default="",
        help=(
            "Optional manifest: JSONL rows with a rel_filepath key, "
            "or a flat list of relative paths (one per line)."))
    path_to_audio_parser.add_argument(
        "--manifest-output-filepath",
        default="",
        help=(
            "Optional JSONL manifest of output rel_filepath, mimetype, codec, and size."))
    path_to_audio_parser.add_argument(
        "--output-mimetype",
        default="",
        metavar="OUTPUT_MIMETYPE",
        help=(
            "Target audio MIME type (default audio/mpeg). "
            "Examples: audio/mpeg, audio/mp4, audio/wav."))

    audio_to_transcripts_parser = subparsers.add_parser(
        "audio_to_transcripts",
        help="Transcribe audio files with ElevenLabs Speech-to-Text.")
    audio_to_transcripts_parser.add_argument(
        "input_directory_path",
        help="Directory containing source audio files.")
    audio_to_transcripts_parser.add_argument(
        "output_directory_path",
        help="Directory that receives .txt and .json transcripts per input file.")
    audio_to_transcripts_parser.add_argument(
        "--manifest-input-filepath",
        default="",
        help=(
            "Optional manifest: JSONL rows with a rel_filepath key, "
            "or a flat list of relative paths (one per line)."))
    audio_to_transcripts_parser.add_argument(
        "--manifest-output-filepath",
        default="",
        help="Optional JSONL manifest; each line is {\"rel_filepath\": \"...\"} per output file.")
    audio_to_transcripts_parser.add_argument(
        "--language-code",
        default="",
        metavar="LANGUAGE_CODE",
        help=(
            "Optional ISO-639-1 or ISO-639-3 source language; "
            "omitted lets ElevenLabs auto-detect."))
    return parser


def _ensure_ffmpeg_available():
    """
    Fail when ffmpeg or ffprobe is not on PATH.
    """

    if shutil.which("ffmpeg") is None:
        message = "ffmpeg not found on PATH; required for path_to_audio"
        raise RuntimeError(message)

    if shutil.which("ffprobe") is None:
        message = "ffprobe not found on PATH; required for path_to_audio"
        raise RuntimeError(message)


def _optional_filepath(flag_value):
    """
    Map an empty argparse string to None for optional manifest paths.
    """

    if flag_value is None:
        return None

    if flag_value.strip() == "":
        return None

    return flag_value.strip()


def main(argv=None):
    """
    CLI entry point registered as the ``ellb`` console script.
    """

    if argv is None:
        argv = sys.argv[1:]

    parser = _build_argument_parser()
    namespace = parser.parse_args(argv)
    manifest_input_filepath = _optional_filepath(namespace.manifest_input_filepath)
    manifest_output_filepath = _optional_filepath(namespace.manifest_output_filepath)

    if namespace.subcommand == "path_to_audio":
        _ensure_ffmpeg_available()
        output_mimetype = batch_path_to_audio.resolve_default_output_mimetype(
            namespace.output_mimetype)
        batch_path_to_audio.run_path_to_audio(
            namespace.input_directory_path,
            namespace.output_directory_path,
            manifest_input_filepath,
            manifest_output_filepath,
            output_mimetype)

        return 0

    if namespace.subcommand == "audio_to_transcripts":
        language_code = _optional_filepath(namespace.language_code)
        batch_audio_to_transcripts.run_audio_to_transcripts(
            namespace.input_directory_path,
            namespace.output_directory_path,
            manifest_input_filepath,
            manifest_output_filepath,
            language_code)

        return 0

    parser.error("unknown subcommand: {name}".format(name=namespace.subcommand))

    return 2


if __name__ == "__main__":
    raise SystemExit(main())