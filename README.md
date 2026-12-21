# news-archive
a shared repo for me and my agents to share the latest news through md files

## What is in it

| Path | What it is |
|---|---|
| `news/<topic>/YYYY-MM-DD-<topic>-News.md` | the daily notes, one folder per topic |
| `reports/YYYY-Www-feed-health.md` | the weekly feed health dashboard |
| `config/feeds.txt` | the feeds that are read, one per line |
| `agents/daily-digest.md` | instructions for the agent that writes the daily notes |
| `agents/weekly-feed-health.md` | instructions for the agent that writes the weekly dashboard |
| `logs/feeds.csv` | one line per feed and per run: id, start, end, HTTP code, retries, size, entries |
| `scripts/` | the feed reader (`fetch_feeds.py`) and the stats (`feed_stats.py`) |
| `sync/news-sync`, `install.sh` | the Mac sync tool and its installer |

Two Claude cloud scheduled tasks keep it up to date. The daily one follows
`agents/daily-digest.md`, and the weekly one follows `agents/weekly-feed-health.md`. Both
push to `main`. To change the feeds or the writing, edit those files: the next run uses them.

## Sync the news to your Mac

You need macOS and git (`xcode-select --install` if it is missing). No GitHub account,
Claude or token is needed, and nothing asks for `sudo`.

**1. Install.** Paste this in Terminal:

```bash
curl -fsSL https://github.com/rhwy/news-archive/raw/main/install.sh | bash -s -- https://github.com/rhwy/news-archive
```

The installer asks two questions:

1. **Which repository to sync.** Press Enter for the one above, or type another, such as
   your own fork.
2. **Which local folder receives the notes**, for example `~/Notes/News` or a folder in
   your Obsidian vault. It offers to create the folder if needed. Each topic gets its own
   subfolder.

To skip the questions, add `--dest <folder> --yes`, and `--since YYYY-MM-DD` to also
fetch older notes. Read [install.sh](install.sh) and [sync/news-sync](sync/news-sync)
first if you like: the installer only downloads `news-sync` from the repository you give
it and runs `news-sync install`.

**2. That's it.** The sync runs at login, on wake-up and twice an hour. It catches up on
every day missed, never overwrites a note, and does not bring back one you deleted or moved.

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
| `REPO_URL`, `BRANCH` | where the notes come from |
| `DEST` | local folder that receives them |
| `NEWS_DIR` | folder of the repository to copy, `news` by default; each subfolder is a topic |
| `FOLDERS` | to pick topics or rename them: `"news/AI:AI news/Dotnet:DotNet"` |
| `SINCE` | ignore notes older than this day |
| `NOTIFY` | macOS notification when notes arrive, `yes` or `no` |

To update news-sync, run the install command again: your settings are kept.

**If nothing arrives,** run `~/.local/bin/news-sync status` and read the log.
`Operation not permitted` means macOS is blocking background access to the folder: allow
`/bin/bash` in System Settings > Privacy & Security > Full Disk Access, or pick a folder
outside Documents, Desktop and cloud drives.

### Without the installer (any system)

Clone the repository and run `git pull` whenever you want the latest notes. They are in
`news/`.

## Run your own digest

1. Fork this repository and change `config/feeds.txt` and `agents/` to your taste.
2. Create a Claude cloud environment with full network access, and a daily cloud scheduled
   task on your fork with this prompt (choose your time zone):

   > Follow agents/daily-digest.md in the repository checked out in your working
   > directory. Use the Europe/Paris time zone for today's date. Push the notes straight
   > to main.

3. Optionally add a weekly task with the prompt "Follow agents/weekly-feed-health.md".
4. In the install command above, replace both repository addresses with your fork's.
