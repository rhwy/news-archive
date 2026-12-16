#!/bin/bash
# One-line installer for news-sync (macOS):
#   curl -fsSL https://raw.githubusercontent.com/rhwy/news-archive/main/install.sh | bash
# Options go after "bash -s --", for example: ... | bash -s -- --dest "$HOME/Vault/News" --yes
set -euo pipefail

# Everything is in a function so that a partial download runs nothing.
main() {
  local url="https://raw.githubusercontent.com/rhwy/news-archive/main/sync/news-sync"
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  echo "Downloading news-sync..."
  curl -fsSL "$url" -o "$tmp/news-sync"
  /bin/bash "$tmp/news-sync" install "$@"
}

main "$@"
