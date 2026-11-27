# ellb

Batch media tools: extract audio from files in a directory (`path_to_audio`) and transcribe audio with ElevenLabs (`audio_to_transcripts`).

## Prerequisites

- Python 3.11+ (see `.python-version`; use pyenv when present)
- **ffmpeg** and **ffprobe** on `PATH` (required for `path_to_audio`)
- **ElevenLabs API key** for `audio_to_transcripts`

## Install

```bash
./script/install.sh
```

## Docker

Build the image (tag `ellb:local`, override with `ELLB_DOCKER_IMAGE`):

```bash
./script/build.sh
```

Run via the wrapper (same CLI as native `ellb`; builds the image on first run if missing):

```bash
cd /path/to/your/media
export ELEVENLABS_API_KEY='your-api-key'
./script/docker.sh path_to_audio ./videos ./audio
```

`script/docker.sh` bind-mounts the **current working directory** to the same path in the container (so `./videos` resolves identically on host and guest), and mount **`src/`** into the image so code changes apply without rebuild. It forwards **`ELEVENLABS_API_KEY`** when set. Run **`./script/docker.sh --build`** after dependency changes. Use **`ELLB_DOCKER_RUN_ARGS`** for extra `docker run` flags.

## Environment

```bash
export ELEVENLABS_API_KEY='your-api-key'
```

## Examples

Convert every file in a folder to MP3 audio:

```bash
ellb path_to_audio /path/to/videos /path/to/audio
```

Cherry-pick inputs from a JSONL manifest and write an output manifest:

```bash
ellb path_to_audio /path/to/videos /path/to/audio \
  --manifest-input-filepath inputs.jsonl \
  --manifest-output-filepath outputs.jsonl
```

JSONL input lines look like `{"rel_filepath": "clips/episode.mp4"}`. A non-JSONL manifest is one relative path per line (nested paths allowed). Output files preserve the same relative layout under the output directory.

Transcribe audio with **Scribe v3** (optional source language; omit for auto-detect):

```bash
ellb audio_to_transcripts /path/to/audio /path/to/transcripts \
  --language-code eng
```

Each input produces `{stem}.txt` and `{stem}.json`. See [FEATURES.md](FEATURES.md) for manifest fields.

## Test

```bash
./script/test.sh
```