# news-archive
a shared repo for me and my agents to share the latest news through md files

## How it works

1. Every morning at 07:00 (Lisbon), a Claude cloud task follows [AGENT.md](AGENT.md),
   reads the feeds in [config/feeds.txt](config/feeds.txt) and commits two notes:
   `news/AI/YYYY-MM-DD-AI-News.md` and `news/Dotnet/YYYY-MM-DD-Dotnet-News.md`.
2. On the Mac, `news-sync` copies the new notes into the Obsidian vault.

To change the feeds, edit `config/feeds.txt`. To change what gets picked or how it is
written, edit `AGENT.md`. Both apply from the next run.

## Sync the news to your Mac

Anyone can use this: no GitHub account, no Claude, no tokens. You need macOS and git
(`xcode-select --install` if it is missing). The notes are plain Markdown, so any folder
works, in an Obsidian vault or not.

**1. Install.** Paste this in Terminal and give the folder that should receive the notes:

```bash
curl -fsSL https://raw.githubusercontent.com/rhwy/news-archive/main/install.sh | bash
```

Or with everything on the command line, here with the notes since December 16:

```bash
curl -fsSL https://raw.githubusercontent.com/rhwy/news-archive/main/install.sh | bash -s -- --yes --dest "$HOME/MyVault/News" --since 2026-12-16
```

You can read the scripts first: [install.sh](install.sh) downloads
[sync/news-sync](sync/news-sync) and runs its installer. Nothing needs `sudo`.

**2. That's it.** Notes arrive in the `AI` and `Dotnet` subfolders. The sync runs at
login, on wake-up and twice an hour. It catches up on every day missed, never overwrites
a note, and does not bring back one you deleted or moved.

**3. Check or change it.**

| Command | What it does |
|---|---|
| `~/.local/bin/news-sync status` | settings, last sync and log |
| `~/.local/bin/news-sync run` | sync now |
| `~/.local/bin/news-sync config` | edit the settings |
| `~/.local/bin/news-sync uninstall` | remove the sync, keep the notes |

Settings are in `~/.config/news-sync/config`:

| Setting | Meaning |
|---|---|
| `DEST` | folder that receives the notes |
| `FOLDERS` | what to copy and where, as `repo-folder:subfolder`. For AI only: `"news/AI:AI"` |
| `SINCE` | ignore notes older than this day |
| `NOTIFY` | macOS notification when notes arrive, `yes` or `no` |
| `REPO_URL`, `BRANCH` | source, if you use your own fork |

To update news-sync, run the install command again: your settings are kept.

**If nothing arrives,** run `~/.local/bin/news-sync status` and read the log.
`Operation not permitted` means macOS is blocking background access to the folder: allow
`/bin/bash` in System Settings > Privacy & Security > Full Disk Access, or pick a folder
outside Documents, Desktop and cloud drives.

### Without the installer (any system)

```bash
git clone https://github.com/rhwy/news-archive.git
```

Run `git pull` in that folder whenever you want the latest notes, or clone it inside your
vault. The notes are in `news/`.
