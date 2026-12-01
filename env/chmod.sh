#!/usr/bin/env bash
cd "$(dirname "${BASH_SOURCE[0]}")" || { echo 'failed to cd to script dir'; exit 1; }
find . -maxdepth 1 -type f ! -name '.*' ! -name 'chmod.sh' -exec chmod 600 {} +
