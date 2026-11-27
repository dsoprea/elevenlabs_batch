#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

usage_help() {
  echo "Usage: $(basename "$0") [-h] [pytest arguments...]"
  echo "  -h, --help  Show this help"
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h | --help)
      usage_help
      exit 0
      ;;
    *)
      break
      ;;
  esac
done

cd "${ROOT}"
python -m pytest -q "$@"