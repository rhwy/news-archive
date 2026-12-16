# news-archive
a shared repo for me and my agents to share the latest news through md files

## How it works

1. Every morning at 07:00 (Lisbon), a Claude cloud task follows [AGENT.md](AGENT.md),
   reads the feeds in [config/feeds.txt](config/feeds.txt) and commits two notes:
   `news/AI/YYYY-MM-DD-AI-News.md` and `news/Dotnet/YYYY-MM-DD-Dotnet-News.md`.
2. On the Mac, `news-sync` copies the new notes into the Obsidian vault.

To change the feeds, edit `config/feeds.txt`. To change what gets picked or how it is
written, edit `AGENT.md`. Both apply from the next run.

## Install the sync (macOS)

```bash
git clone https://github.com/rhwy/news-archive.git && ./news-archive/sync/news-sync install
```

It asks for the vault folder and starts right away. The clone can be deleted afterwards.
To skip the question:

```bash
./news-archive/sync/news-sync install --yes --dest "/path/to/vault/News" --since 2026-12-16
```

The sync runs at login, on wake-up and twice an hour. It catches up on every day missed,
never overwrites a note, and does not bring back a note you deleted or moved.

| Command (`~/.local/bin/news-sync`) | What it does |
|---|---|
| `news-sync run` | sync now |
| `news-sync status` | settings, last sync and log |
| `news-sync config` | edit the settings |
| `news-sync uninstall` | remove the sync, keep the notes |

Settings are in `~/.config/news-sync/config`: source repo and branch, vault folder,
which folders to copy and where, start date, and notifications.

If the log says `Operation not permitted`, macOS is blocking background access to the
vault. Allow `/bin/bash` in System Settings > Privacy & Security > Full Disk Access, or
run `news-sync run` from a terminal.
