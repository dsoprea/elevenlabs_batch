# Features

## Docker

- Image built from the repository `Dockerfile` (Python 3.12, ffmpeg/ffprobe, `ellb` as `ENTRYPOINT`).
- `./script/docker.sh` runs the image and appends your arguments to `ellb`; forwards local `ELEVENLABS_API_KEY` when set.
- Default: bind-mount `pwd` to the same path in the container (`-v` + `-w`) so relative paths match host and guest.
- Optional `ELLB_DOCKER_RUN_ARGS` for extra `docker run` flags; `ELLB_DOCKER_SKIP_WORKDIR_BIND=1` disables the default mount.

## `ellb` CLI

| Subcommand | Purpose |
|------------|---------|
| `path_to_audio` | Convert media files in an input directory to audio files in an output directory |
| `audio_to_transcripts` | Call ElevenLabs Speech-to-Text for each input audio file |

Both subcommands show a **tqdm** progress bar on stderr.

### Shared flags

| Flag | Behavior |
|------|----------|
| `input_directory_path` (positional) | Directory holding source files |
| `output_directory_path` (positional) | Directory for outputs |
| `--manifest-input-filepath` | Optional cherry-pick list: JSONL with `rel_filepath` per row, or one relative path per line |
| `--manifest-output-filepath` | Optional JSONL manifest of per-file results |

When `--manifest-input-filepath` is omitted, every **file** under the input directory is processed (recursive walk, sorted by `rel_filepath`).

### `path_to_audio`

- Default output MIME type: `audio/mpeg` (MP3). Override with `--output-mimetype` (`audio/mp4`, `audio/wav`, …).
- Outputs mirror input layout: `nested/foo.mp4` becomes `nested/foo.mp3` under the output directory.
- Output manifest rows: `rel_filepath`, `mimetype`, `codec`, `size` (bytes).

### `audio_to_transcripts`

- Requires `ELEVENLABS_API_KEY` in the environment.
- Uses ElevenLabs **Scribe v3** (`scribe_v3`) for every transcription request.
- Optional `--language-code` (ISO-639-1 or ISO-639-3); when omitted, ElevenLabs detects language.
- Per input: `{stem}.txt` (plain text) and `{stem}.json` (full API payload).
- Transcript outputs use the same relative path as the input with `.txt` and `.json` extensions.
- Output manifest rows: `rel_filepath`, `transcript_json_rel_filepath`, `transcript_txt_rel_filepath`, `language_code`, `mimetype`, `codec`, `size` (input file).