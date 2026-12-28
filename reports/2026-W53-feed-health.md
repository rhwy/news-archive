---
title: "Feed health 2026-W53"
created: 2026-12-28
tags:
  - news
  - feeds
---

# Feed health — 2026-W53

## Summary
Reliability is high: 18 of 19 feeds loaded with entries on every fetch, with no retries, no empty 200s and nothing slower than 1.4 s. The one failure is r/LocalLLaMA, which has returned HTTP 404 on all 8 fetches since logging began and feeds nothing to the notes. Five feeds added last week (Khalid Abuhakmeh, Foundry, GitHub AI, OpenAI, Google AI) all work, but Foundry and Google AI publish little and barely reach the notes. Only 8 days of data exist, so no time-based drop rule can apply and verdicts are provisional. Drop r/LocalLLaMA, watch the quiet feeds, and consider the five new candidates below.

## Recommendations
| Feed | Verdict | Reason |
|---|---|---|
| .NET Blog | keep | OK, 0.5 s; about 3 notes items cite it directly |
| Andrew Lock | watch | OK, but 0 new entries this week and nothing in the notes |
| Meziantou's blog | keep | OK; about 9 notes items link to it |
| Dotnet Ketchup | keep | OK, 1.1 new/day; 5 notes items via it |
| Dew Drop | keep | OK; feeds the most notes items (about 32 via it) |
| Richard Seroter | keep | OK; 4 notes items via it |
| Khalid Abuhakmeh | keep | OK; about 3 direct links in the notes, though no new post this week |
| Simon Willison | keep | OK, 2.4 new/day; cited in the AI notes every week |
| Sebastian Raschka | watch | OK, but about 1 mention in the notes and 0.3 new/day |
| Hugging Face Blog | watch | OK, 0.1 s, but only about 1 mention in the notes |
| Hugging Face Papers | keep | OK, 14 new/day; papers appear in "Also noted" (about 5 links) |
| Interconnects | watch | OK, but 0 new entries this week and nothing in the notes |
| r/LocalLLaMA | drop | HTTP 404 on 8 of 8 fetches, never loaded, nothing in the notes. It reaches the 10-fetch rule in 2 days |
| Latent Space | keep | OK, 1.1 new/day; about 14 mentions in the notes |
| Microsoft Foundry | watch | OK, but 0 new entries this week and nothing in the notes |
| GitHub Blog AI & ML | keep | OK, 0.2 new/day; 2 direct links in the notes |
| OpenAI News | keep | OK; 4 direct links to official announcements |
| Google AI Blog | watch | OK, but 0.0 new/day and only about 2 links in the notes |
| Hacker News | keep | OK, 24 new/day; about 16 notes items via it |

Empty 200s: none. Slow feeds (over 10 s): none. Retries: none.

## Feeds to try
All five loaded with `scripts/fetch_feeds.py --check` on 2026-12-28.

| Feed | Covers | Posts/week | Line for config/feeds.txt |
|---|---|---|---|
| Visual Studio blog | Official Visual Studio and .NET tooling news, Copilot in the IDE | about 1.6 | `visualstudio | dotnet | Visual Studio Blog | https://devblogs.microsoft.com/visualstudio/feed/` |
| JetBrains .NET blog | Rider, ReSharper and .NET ecosystem posts | about 1.5 | `jb-dotnet | dotnet | JetBrains .NET Blog | https://blog.jetbrains.com/dotnet/feed/` |
| Steven Giesel | Hands-on .NET and C# posts by a maintainer-level author | about 1.2 | `giesel | dotnet | Steven Giesel | https://steven-giesel.com/feed.rss` |
| Google DeepMind blog | Research and model announcements, primary source | about 2.5 | `deepmind | ai | Google DeepMind Blog | https://deepmind.google/blog/rss.xml` |
| Martin Fowler | Software design and AI-assisted engineering practice | about 2 | `fowler | ai | Martin Fowler | https://martinfowler.com/feed.atom` |

Not proposed: Anthropic news RSS (HTTP 404); LangChain blog (XML parse error); Armin Ronacher (0.6 posts/week), JetBrains AI blog (1.2/week but mostly product news), Semantic Kernel (0.8/week), One Useful Thing (0.3/week), Huyen Chip, Ben Morris and Thomas Claudius Huber (stale).

## This week
128 fetches over 7 day(s).

| Feed | Fetches | OK | Retries (avg) | Time s (avg) | Size KB (median) | Items (avg) | New/day | Empty 200 | Last OK | Last error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| .NET Blog | 7 | 100% | 0.0 | 0.5 | 324 | 10 | 0.1 | 0 | 2026-12-28 |  |
| Andrew Lock | 7 | 100% | 0.0 | 0.7 | 1268 | 25 | 0.0 | 0 | 2026-12-28 |  |
| Meziantou's blog | 7 | 100% | 0.0 | 0.5 | 9 | 10 | 0.3 | 0 | 2026-12-28 |  |
| Dotnet Ketchup | 7 | 100% | 0.0 | 1.0 | 88 | 297 | 1.1 | 0 | 2026-12-28 |  |
| Dew Drop | 7 | 100% | 0.0 | 1.4 | 445 | 20 | 0.6 | 0 | 2026-12-28 |  |
| Richard Seroter | 7 | 100% | 0.0 | 0.5 | 63 | 10 | 0.6 | 0 | 2026-12-28 |  |
| Khalid Abuhakmeh | 6 | 100% | 0.0 | 1.1 | 1458 | 20 | 0.0 | 0 | 2026-12-28 |  |
| Simon Willison | 7 | 100% | 0.0 | 0.4 | 66 | 30 | 2.4 | 0 | 2026-12-28 |  |
| Sebastian Raschka | 7 | 100% | 0.0 | 0.4 | 2569 | 20 | 0.3 | 0 | 2026-12-28 |  |
| Hugging Face Blog | 7 | 100% | 0.0 | 0.1 | 31 | 100 | 0.3 | 0 | 2026-12-28 |  |
| Hugging Face Papers | 7 | 100% | 0.0 | 0.3 | 299 | 50 | 14.4 | 0 | 2026-12-28 |  |
| Interconnects | 7 | 100% | 0.0 | 0.2 | 542 | 20 | 0.0 | 0 | 2026-12-28 |  |
| r/LocalLLaMA | 7 | 0% | 0.0 | 0.1 | 0 | 0 | 0.0 | 0 | never | 2026-12-28: HTTP 404 |
| Latent Space | 7 | 100% | 0.0 | 0.4 | 1124 | 20 | 1.1 | 0 | 2026-12-28 |  |
| Microsoft Foundry | 6 | 100% | 0.0 | 0.2 | 168 | 10 | 0.0 | 0 | 2026-12-28 |  |
| GitHub Blog AI & ML | 6 | 100% | 0.0 | 0.3 | 218 | 10 | 0.2 | 0 | 2026-12-28 |  |
| OpenAI News | 6 | 100% | 0.0 | 0.3 | 897 | 1492 | 0.3 | 0 | 2026-12-28 |  |
| Google AI Blog | 6 | 100% | 0.0 | 0.3 | 31 | 20 | 0.0 | 0 | 2026-12-28 |  |
| Hacker News | 7 | 100% | 0.0 | 0.3 | 11 | 30 | 24.3 | 0 | 2026-12-28 |  |

## All time
142 fetches over 8 day(s).

| Feed | Fetches | OK | Retries (avg) | Time s (avg) | Size KB (median) | Items (avg) | New/day | Empty 200 | Last OK | Last error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| .NET Blog | 8 | 100% | 0.0 | 0.5 | 324 | 10 | 0.1 | 0 | 2026-12-28 |  |
| Andrew Lock | 8 | 100% | 0.0 | 0.7 | 1268 | 25 | 0.0 | 0 | 2026-12-28 |  |
| Meziantou's blog | 8 | 100% | 0.0 | 0.5 | 9 | 10 | 0.2 | 0 | 2026-12-28 |  |
| Dotnet Ketchup | 8 | 100% | 0.0 | 0.9 | 88 | 297 | 1.2 | 0 | 2026-12-28 |  |
| Dew Drop | 8 | 100% | 0.0 | 1.4 | 451 | 20 | 0.5 | 0 | 2026-12-28 |  |
| Richard Seroter | 8 | 100% | 0.0 | 0.5 | 64 | 10 | 0.5 | 0 | 2026-12-28 |  |
| Khalid Abuhakmeh | 6 | 100% | 0.0 | 1.1 | 1458 | 20 | 0.0 | 0 | 2026-12-28 |  |
| Simon Willison | 8 | 100% | 0.0 | 0.4 | 66 | 30 | 2.2 | 0 | 2026-12-28 |  |
| Sebastian Raschka | 8 | 100% | 0.0 | 0.4 | 2569 | 20 | 0.2 | 0 | 2026-12-28 |  |
| Hugging Face Blog | 8 | 100% | 0.0 | 0.1 | 31 | 100 | 0.2 | 0 | 2026-12-28 |  |
| Hugging Face Papers | 8 | 100% | 0.0 | 0.2 | 296 | 50 | 15.5 | 0 | 2026-12-28 |  |
| Interconnects | 8 | 100% | 0.0 | 0.3 | 542 | 20 | 0.0 | 0 | 2026-12-28 |  |
| r/LocalLLaMA | 8 | 0% | 0.0 | 0.1 | 0 | 0 | 0.0 | 0 | never | 2026-12-28: HTTP 404 |
| Latent Space | 8 | 100% | 0.0 | 0.4 | 1097 | 20 | 1.0 | 0 | 2026-12-28 |  |
| Microsoft Foundry | 6 | 100% | 0.0 | 0.2 | 168 | 10 | 0.0 | 0 | 2026-12-28 |  |
| GitHub Blog AI & ML | 6 | 100% | 0.0 | 0.3 | 218 | 10 | 0.2 | 0 | 2026-12-28 |  |
| OpenAI News | 6 | 100% | 0.0 | 0.3 | 897 | 1492 | 0.3 | 0 | 2026-12-28 |  |
| Google AI Blog | 6 | 100% | 0.0 | 0.3 | 31 | 20 | 0.0 | 0 | 2026-12-28 |  |
| Hacker News | 8 | 100% | 0.0 | 0.3 | 11 | 30 | 23.6 | 0 | 2026-12-28 |  |
