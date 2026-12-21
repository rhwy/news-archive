#!/bin/bash
# Installer for news-sync (macOS). Pass it the repository you downloaded it from:
#   curl -fsSL <repository>/raw/main/install.sh | bash -s -- <repository>
# It asks which repository to sync (that one by default) and where to put the notes.
# More options: news-sync help. Example: ... | bash -s -- <repository> --dest ~/Notes/News --yes
set -euo pipefail

# Everything is in a function so that a partial download runs nothing.
main() {
  local source="" branch="main" args=()
  while [ $# -gt 0 ]; do
    case "$1" in
      --source) source="${2:-}"; shift 2 ;;
      --branch) branch="${2:-main}"; args+=(--branch "$branch"); shift 2 ;;
      --yes)    args+=(--yes); shift ;;
      --*)      args+=("$1" "${2:-}"); shift 2 ;;
      *)        source="$1"; shift ;;
    esac
  done
  if [ -z "$source" ]; then
    { true < /dev/tty; } 2>/dev/null || { echo "Give the repository URL: ... | bash -s -- <repository>" >&2; exit 1; }
    printf 'Git repository with the news (for example https://github.com/owner/news-archive): ' > /dev/tty
    read -r source < /dev/tty
  fi
  source="${source%/}"; source="${source%.git}"
  case "$source" in github.com/*) source="https://$source" ;; esac
  case "$source" in
    https://github.com/*/*) ;;
    *) echo "This installer downloads from GitHub only: $source" >&2; exit 1 ;;
  esac

  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  echo "Downloading news-sync from $source..."
  curl -fsSL "$source/raw/$branch/sync/news-sync" -o "$tmp/news-sync"
  NEWS_SYNC_SOURCE="$source" /bin/bash "$tmp/news-sync" install ${args[@]+"${args[@]}"}
}

main "$@"
