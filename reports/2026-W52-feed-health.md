---
title: "Feed health 2026-W52"
created: 2026-12-21
tags:
  - news
  - feeds
---

# Feed health — 2026-W52

## Summary
This is the first week of logging: one fetch per feed, so all verdicts are provisional. 13 of 14 feeds loaded with entries and no feed was slow or needed retries. r/LocalLLaMA returned HTTP 404 and has never worked, and no note this week cites it (Reddit probably blocks the RSS request). Andrew Lock and Meziantou rarely appear in the notes; Dew Drop, Hacker News, Seroter and Latent Space do most of the feeding. Remove or replace r/LocalLLaMA if it still fails next week, and try the five new feeds below.

## Recommendations
| Feed | Verdict | Reason |
|---|---|---|
| .NET Blog | keep | OK, 0.5 s; about 8 mentions in the notes |
| Andrew Lock | watch | OK, but no mention in this week's notes (provisional) |
| Meziantou's blog | keep | OK; about 4 mentions in the notes |
| Dotnet Ketchup | keep | OK, 2 new entries/day; 3 notes items via it |
| Dew Drop | keep | OK; feeds the most notes items (about 30) |
| Richard Seroter | keep | OK; about 6 notes items |
| Simon Willison | keep | OK; cited in every daily AI note |
| Sebastian Raschka | watch | OK, but few items in the notes (about 1); posts rarely |
| Hugging Face Blog | keep | OK, 0.1 s; about 8 mentions |
| Hugging Face Papers | keep | OK, 23 new/day; about 4 mentions |
| Interconnects | watch | OK, but only about 1 mention in the notes |
| r/LocalLLaMA | watch | HTTP 404 on the only fetch; nothing in the notes. Drop if it fails again once there are 10 fetches |
| Latent Space | keep | OK; about 18 mentions |
| Hacker News | keep | OK, 19 new/day; about 15 notes items via it |

Empty 200s: none. Data covers 1 day, so no drop rule can apply yet.

## Feeds to try
All five loaded with `scripts/fetch_feeds.py --check` on 2026-12-21.

| Feed | Covers | Posts/week | Line for config/feeds.txt |
|---|---|---|---|
| Khalid Abuhakmeh | .NET, ASP.NET, tooling (maintainer-level posts) | about 2 | `khalid | dotnet | Khalid Abuhakmeh | https://khalidabuhakmeh.com/feed.xml` |
| Microsoft Foundry blog | Azure AI / agent platform from Microsoft | about 2.5 | `foundry | ai | Microsoft Foundry Blog | https://devblogs.microsoft.com/foundry/feed/` |
| GitHub Blog: AI & ML | Copilot and AI-assisted engineering | about 6 | `github-ai | ai | GitHub Blog AI & ML | https://github.blog/ai-and-ml/feed/` |
| OpenAI News | Official OpenAI announcements | about 2.6 | `openai | ai | OpenAI News | https://openai.com/news/rss.xml` |
| Google AI blog | Gemini and Google AI announcements | about 9.5 | `google-ai | ai | Google AI Blog | https://blog.google/technology/ai/rss/` |

Not proposed: Anthropic news RSS and DeepLearning.AI The Batch (HTTP 404); Lilian Weng, Chip Huyen and AINews (stale).

## This week
14 fetches over 1 day(s).

| Feed | Fetches | OK | Retries (avg) | Time s (avg) | Size KB (median) | Items (avg) | New/day | Empty 200 | Last OK | Last error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| .NET Blog | 1 | 100% | 0.0 | 0.5 | 306 | 10 | 0.0 | 0 | 2026-12-21 |  |
| Andrew Lock | 1 | 100% | 0.0 | 0.6 | 1268 | 25 | 0.0 | 0 | 2026-12-21 |  |
| Meziantou's blog | 1 | 100% | 0.0 | 0.4 | 9 | 10 | 0.0 | 0 | 2026-12-21 |  |
| Dotnet Ketchup | 1 | 100% | 0.0 | 0.8 | 88 | 297 | 2.0 | 0 | 2026-12-21 |  |
| Dew Drop | 1 | 100% | 0.0 | 1.2 | 462 | 20 | 0.0 | 0 | 2026-12-21 |  |
| Richard Seroter | 1 | 100% | 0.0 | 0.5 | 67 | 10 | 0.0 | 0 | 2026-12-21 |  |
| Simon Willison | 1 | 100% | 0.0 | 0.4 | 93 | 30 | 1.0 | 0 | 2026-12-21 |  |
| Sebastian Raschka | 1 | 100% | 0.0 | 0.6 | 2714 | 20 | 0.0 | 0 | 2026-12-21 |  |
| Hugging Face Blog | 1 | 100% | 0.0 | 0.1 | 31 | 100 | 0.0 | 0 | 2026-12-21 |  |
| Hugging Face Papers | 1 | 100% | 0.0 | 0.2 | 293 | 50 | 23.0 | 0 | 2026-12-21 |  |
| Interconnects | 1 | 100% | 0.0 | 0.5 | 542 | 20 | 0.0 | 0 | 2026-12-21 |  |
| r/LocalLLaMA | 1 | 0% | 0.0 | 0.1 | 0 | 0 | 0.0 | 0 | never | 2026-12-21: HTTP 404 |
| Latent Space | 1 | 100% | 0.0 | 0.4 | 997 | 20 | 0.0 | 0 | 2026-12-21 |  |
| Hacker News | 1 | 100% | 0.0 | 0.4 | 11 | 30 | 19.0 | 0 | 2026-12-21 |  |

## All time
14 fetches over 1 day(s).

| Feed | Fetches | OK | Retries (avg) | Time s (avg) | Size KB (median) | Items (avg) | New/day | Empty 200 | Last OK | Last error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| .NET Blog | 1 | 100% | 0.0 | 0.5 | 306 | 10 | 0.0 | 0 | 2026-12-21 |  |
| Andrew Lock | 1 | 100% | 0.0 | 0.6 | 1268 | 25 | 0.0 | 0 | 2026-12-21 |  |
| Meziantou's blog | 1 | 100% | 0.0 | 0.4 | 9 | 10 | 0.0 | 0 | 2026-12-21 |  |
| Dotnet Ketchup | 1 | 100% | 0.0 | 0.8 | 88 | 297 | 2.0 | 0 | 2026-12-21 |  |
| Dew Drop | 1 | 100% | 0.0 | 1.2 | 462 | 20 | 0.0 | 0 | 2026-12-21 |  |
| Richard Seroter | 1 | 100% | 0.0 | 0.5 | 67 | 10 | 0.0 | 0 | 2026-12-21 |  |
| Simon Willison | 1 | 100% | 0.0 | 0.4 | 93 | 30 | 1.0 | 0 | 2026-12-21 |  |
| Sebastian Raschka | 1 | 100% | 0.0 | 0.6 | 2714 | 20 | 0.0 | 0 | 2026-12-21 |  |
| Hugging Face Blog | 1 | 100% | 0.0 | 0.1 | 31 | 100 | 0.0 | 0 | 2026-12-21 |  |
| Hugging Face Papers | 1 | 100% | 0.0 | 0.2 | 293 | 50 | 23.0 | 0 | 2026-12-21 |  |
| Interconnects | 1 | 100% | 0.0 | 0.5 | 542 | 20 | 0.0 | 0 | 2026-12-21 |  |
| r/LocalLLaMA | 1 | 0% | 0.0 | 0.1 | 0 | 0 | 0.0 | 0 | never | 2026-12-21: HTTP 404 |
| Latent Space | 1 | 100% | 0.0 | 0.4 | 997 | 20 | 0.0 | 0 | 2026-12-21 |  |
| Hacker News | 1 | 100% | 0.0 | 0.4 | 11 | 30 | 19.0 | 0 | 2026-12-21 |  |
