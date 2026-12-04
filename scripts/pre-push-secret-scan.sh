#!/bin/sh
set -eu
if ! command -v gitleaks >/dev/null 2>&1; then
  echo "ERROR: gitleaks is required. Install it before pushing." >&2
  exit 1
fi
echo "Running Gitleaks before push..."
gitleaks detect --source . --config .gitleaks.toml --redact --no-banner
