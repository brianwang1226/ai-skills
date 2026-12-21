#!/usr/bin/env bash
# gemini-api-cli skill entry point.
# Delegates to the custom.gemini connector wrapper, which injects the
# hsurr: surrogate credential; the real API key never touches this skill.
set -euo pipefail
exec "$HOME/workspace/custom-connectors/custom.gemini/bin/gemini-cli.sh" "$@"
