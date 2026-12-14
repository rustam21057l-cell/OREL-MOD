#!/usr/bin/env bash
set -euo pipefail

UPSTREAM_URL="https://github.com/TelegramMessenger/Telegram-Android.git"
UPSTREAM_DIR="${1:-upstream}"

if [ -e "$UPSTREAM_DIR" ]; then
  echo "Error: $UPSTREAM_DIR already exists. Remove it or choose another directory." >&2
  exit 1
fi

git clone --recursive --shallow-submodules "$UPSTREAM_URL" "$UPSTREAM_DIR"
echo
echo "Telegram Android source is ready in: $UPSTREAM_DIR"
echo "This is upstream source only. OREL MOD patches and app configuration are not applied yet."
