"""Batch transcribe audio files with ElevenLabs."""

import json
import os
import sys

import tqdm

import ellb.config.settings as settings
import ellb.elevenlabs.transcribe as elevenlabs_transcribe
import ellb.manifest.input_list as manifest_input_list
import ellb.manifest.output_jsonl as manifest_output_jsonl
import ellb.manifest.rel_path as manifest_rel_path
import ellb.media.probe as media_probe
import ellb.utility.json_native as json_native


def _transcription_to_mapping(transcription):
    """
    Normalize an ElevenLabs transcription response to a plain dict.
    """

    if isinstance(transcription, dict):
        return dict(transcription)

    if hasattr(transcription, "model_dump"):
        return transcription.model_dump()

    if hasattr(transcription, "dict"):
        return transcription.dict()

    return {"text": str(transcription)}


def _extract_transcript_text(transcription_mapping):
    """
    Read transcript text from a normalized transcription mapping.
    """

    try:
        return transcription_mapping["text"]
    except KeyError:
        return ""


def _extract_language_code(transcription_mapping):
    """
    Read detected or requested language code from a transcription mapping.
    """

    try:
        return transcription_mapping["language_code"]
    except KeyError:
        return ""


def run_audio_to_transcripts(
        input_directory_path,
        output_directory_path,
        manifest_input_filepath,
        manifest_output_filepath,
        language_code):
    """
    Write ``.txt`` and ``.json`` transcripts for each input audio file.
    """

    os.makedirs(output_directory_path, exist_ok=True)
    input_records = manifest_input_list.enumerate_input_files(
        input_directory_path,
        manifest_input_filepath)

    manifest_rows = []
    progress = tqdm.tqdm(
        input_records,
        file=sys.stderr,
        desc="audio_to_transcripts")

    for record in progress:
        input_filepath = record["absolute_filepath"]
        input_rel_filepath = record["rel_filepath"]
        txt_rel_filepath = manifest_rel_path.build_output_rel_filepath(
            input_rel_filepath,
            ".txt")
        json_rel_filepath = manifest_rel_path.build_output_rel_filepath(
            input_rel_filepath,
            ".json")
        txt_filepath = os.path.join(output_directory_path, txt_rel_filepath)
        json_filepath = os.path.join(output_directory_path, json_rel_filepath)
        manifest_rel_path.ensure_parent_directories_for_filepath(txt_filepath)
        manifest_rel_path.ensure_parent_directories_for_filepath(json_filepath)

        transcription = elevenlabs_transcribe.transcribe_audio_filepath(
            input_filepath,
            language_code)
        transcription_mapping = _transcription_to_mapping(transcription)
        native_mapping = json_native.convert_value_to_json_native_types(
            transcription_mapping)
        transcript_text = _extract_transcript_text(native_mapping)

        text_handle = open(txt_filepath, "w", encoding="utf-8")

        try:
            text_handle.write(transcript_text)

            if not transcript_text.endswith("\n"):
                text_handle.write("\n")
        finally:
            text_handle.close()

        json_handle = open(json_filepath, "w", encoding="utf-8")

        try:
            json_text = json.dumps(
                native_mapping,
                indent=2,
                ensure_ascii=False,
                sort_keys=True)
            json_handle.write(json_text)
            json_handle.write("\n")
        finally:
            json_handle.close()

        probe_row = media_probe.probe_media_file(input_filepath)
        manifest_rows.append({
            "rel_filepath": input_rel_filepath,
            "transcript_json_rel_filepath": json_rel_filepath,
            "transcript_txt_rel_filepath": txt_rel_filepath,
            "language_code": _extract_language_code(native_mapping),
            "mimetype": probe_row["mimetype"],
            "codec": probe_row["codec"],
            "size": probe_row["size"]})

    if manifest_output_filepath is not None and manifest_output_filepath.strip() != "":
        manifest_output_jsonl.write_manifest_jsonl(
            manifest_output_filepath,
            manifest_rows)