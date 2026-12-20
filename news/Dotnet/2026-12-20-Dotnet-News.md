---
title: "Dotnet News 2026-12-20"
created: 2026-12-20
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-20

## IDecisionClient: an experimental .NET abstraction for decision models
Microsoft's Luis Quintanilla introduced `IDecisionClient` in `Microsoft.Extensions.AI` (11.1.0). Instead of text, decision models answer closed questions (yes/no, pick an option, score on a scale) and return a probability for each, which suits inputs like emails or screenshots where the app must know how confident the model is before acting. Providers include `Microsoft.Extensions.AI.OpenAI` (OpenAI and Azure OpenAI) and a sample Llama/Ollama client. Catches: it needs the .NET 11 SDK, the post says the API shape is expected to change, probabilities are not calibrated, judges cannot explain verdicts, and there is no built-in OpenTelemetry or caching yet.
Source: [.NET Blog](https://devblogs.microsoft.com/dotnet/decisions-dotnet-preview/) (December 15), via Dotnet Ketchup

## Play sounds from a single-file C# app with `dotnet run ding.cs`
Khalid Abuhakmeh shows a `ding.cs` file-based app that uses the `#:package SoundFlow@1.4.2` directive, so no project file is needed. It generates a success chime or failure tone in memory and can be chained after tests, for example `dotnet test && ./ding.cs success || ./ding.cs fail`. A dependency-free variant shells out to the OS audio player. Catches: it needs .NET 10 or later, the first run is slow while packages restore, and CI agents without audio devices will stay silent or fail.
Source: [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/play-sounds-from-a-single-file-csharp-app/) (December 15), via Dotnet Ketchup

## Fixing NETSDK1045 when building for a newer target framework
The error means the SDK running your build is older than the project's target framework, such as a `net11.0` project on a 10.x SDK. Abuhakmeh lists the usual causes: no matching SDK installed, a `global.json` pin, an outdated CI or Docker image, or several `dotnet` installs on PATH. Fixes are to check `dotnet --list-sdks`, install the right SDK, update `global.json`, or retarget. He notes `rollForward: latestFeature` will not cross from 10.x to 11.x, but `latestMajor` will.
Source: [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/fix-netsdk1045-current-dotnet-sdk-does-not-support-targeting/) (December 18), via Dotnet Ketchup

## Also noted
- **Silk.NET Coffee & Code Catchups:** .NET Foundation video update on the Silk.NET graphics library; title only. [YouTube](https://www.youtube.com/watch?v=g_nrIAuaVPQ)
- **StringStream in .NET 11:** IAmTimCorey video on stream performance; title only. [YouTube](https://www.youtube.com/watch?v=UqPkbXxoOvk)
- **Free alternative to .NET IDEs:** Nick Chapsas video; title only. [YouTube](https://www.youtube.com/watch?v=ntwZ5MrQ1RI)

## Feed status
Checked 6 .NET feeds. The .NET Blog, Andrew Lock, Meziantou, Dew Drop and Seroter had no new items in the window (weekend). Dotnet Ketchup's week 51 page was read; it also repeats the NETSDK1045 post that yesterday's note listed as a headline. No roundup links were available to open, so fewer than 8 were opened. Items: 3 .NET sections and 3 also-noted.
