"""Batch convert input files to audio in an output directory."""

import os
import sys

import tqdm

import ellb.config.settings as settings
import ellb.manifest.input_list as manifest_input_list
import ellb.manifest.output_jsonl as manifest_output_jsonl
import ellb.manifest.rel_path as manifest_rel_path
import ellb.media.input_filter as media_input_filter
import ellb.media.mimetype_map as mimetype_map
import ellb.media.probe as media_probe
import ellb.media.stream_convert as stream_convert


def run_path_to_audio(
        input_directory_path,
        output_directory_path,
        manifest_input_filepath,
        manifest_output_filepath,
        output_mimetype):
    """
    Convert each input file under ``input_directory_path`` to audio in the output directory.
    """

    os.makedirs(output_directory_path, exist_ok=True)
    input_records = manifest_input_list.enumerate_input_files(
        input_directory_path,
        manifest_input_filepath)

    if manifest_input_filepath is None or manifest_input_filepath.strip() == "":
        input_records = [
            record for record in input_records
            if media_input_filter.is_convertible_media_filepath(
                record["absolute_filepath"])]

    if len(input_records) < 1:
        message = "no convertible video or audio files found under {path}".format(
            path=input_directory_path)
        raise ValueError(message)

    extension = mimetype_map.get_output_extension(output_mimetype)
    manifest_rows = []

    progress = tqdm.tqdm(
        input_records,
        file=sys.stderr,
        desc="path_to_audio")

    for record in progress:
        input_filepath = record["absolute_filepath"]
        input_rel_filepath = record["rel_filepath"]
        output_rel_filepath = manifest_rel_path.build_output_rel_filepath(
            input_rel_filepath,
            extension)
        output_filepath = os.path.join(output_directory_path, output_rel_filepath)
        manifest_rel_path.ensure_parent_directories_for_filepath(output_filepath)
        input_mimetype = stream_convert.guess_input_mimetype(input_filepath)

        input_handle = open(input_filepath, "rb")

        try:
            output_handle = open(output_filepath, "wb")

            try:
                stream_convert.convert_stream(
                    input_mimetype,
                    input_handle,
                    output_mimetype,
                    output_handle)
            finally:
                output_handle.close()
        finally:
            input_handle.close()

        probe_row = media_probe.probe_media_file(output_filepath)
        probe_row["rel_filepath"] = output_rel_filepath
        probe_row["mimetype"] = output_mimetype
        manifest_rows.append(probe_row)

    if manifest_output_filepath is not None and manifest_output_filepath.strip() != "":
        manifest_output_jsonl.write_manifest_jsonl(
            manifest_output_filepath,
            manifest_rows)


def resolve_default_output_mimetype(output_mimetype_flag):
    """
    Choose path_to_audio output mimetype from a flag or the package default.
    """

    if output_mimetype_flag is not None and output_mimetype_flag.strip() != "":
        return output_mimetype_flag.strip()

    return settings.DEFAULT_PATH_TO_AUDIO_OUTPUT_MIMETYPE