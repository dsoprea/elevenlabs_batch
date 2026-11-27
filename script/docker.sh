#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
IMAGE_NAME="${ELLB_DOCKER_IMAGE:-ellb:local}"

usage_help() {
  echo "Usage: $(basename "$0") [-h] [--build] [--] <ellb arguments...>"
  echo "  Run ellb inside Docker; extra arguments are passed to the ellb entrypoint."
  echo "  Forwards ELEVENLABS_API_KEY from the local environment when set."
  echo "  By default bind-mounts the current working directory to the same path in"
  echo "  the container (and sets -w to that path) so host and guest paths match."
  echo "  Set ELLB_DOCKER_SKIP_WORKDIR_BIND=1 to skip the default bind mount."
  echo "  Bind-mounts this repo's src/ellb over the image (ro) so CLI changes apply"
  echo "  without rebuild. ELLB_DOCKER_SKIP_SOURCE_MOUNT=1 disables that mount."
  echo "  Optional extra docker run flags via ELLB_DOCKER_RUN_ARGS."
  echo "  -h, --help   Show this help"
  echo "  --build      Build ${IMAGE_NAME} before run"
}

BUILD_FIRST=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h | --help)
      usage_help
      exit 0
      ;;
    --build)
      BUILD_FIRST=1
      shift
      ;;
    --)
      shift
      break
      ;;
    -*)
      echo "error: unknown option: $1" >&2
      usage_help >&2
      exit 1
      ;;
    *)
      break
      ;;
  esac
done

if [[ "${BUILD_FIRST}" -eq 1 ]]; then
  "${ROOT}/script/build.sh"
elif ! docker image inspect "${IMAGE_NAME}" >/dev/null 2>&1; then
  echo "Docker image ${IMAGE_NAME} not found; building..." >&2
  "${ROOT}/script/build.sh"
fi

docker_run_args=()

HOST_WORKDIR="$(pwd)"

if [[ "${ELLB_DOCKER_SKIP_WORKDIR_BIND:-}" != "1" ]]; then
  docker_run_args+=(-v "${HOST_WORKDIR}:${HOST_WORKDIR}" -w "${HOST_WORKDIR}")
fi

if [[ "${ELLB_DOCKER_SKIP_SOURCE_MOUNT:-}" != "1" ]]; then
  docker_run_args+=(-v "${ROOT}/src:/app/src:ro")
fi

if [[ -n "${ELLB_DOCKER_RUN_ARGS:-}" ]]; then
  # shellcheck disable=SC2206
  docker_run_args+=(${ELLB_DOCKER_RUN_ARGS})
fi

if [[ -n "${ELEVENLABS_API_KEY:-}" ]]; then
  docker_run_args+=(-e "ELEVENLABS_API_KEY=${ELEVENLABS_API_KEY}")
fi

exit_code=0

if ! docker run --rm "${docker_run_args[@]}" "${IMAGE_NAME}" "$@"; then
  exit_code=$?
fi

exit "${exit_code}"