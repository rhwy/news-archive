---
title: "Dotnet News 2026-12-16"
created: 2026-12-16
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-16

## IDecisionClient: an experimental .NET API for asking AI models to choose
Microsoft introduced `IDecisionClient` in Microsoft.Extensions.AI (version 11.1.0). You give a decision model a fixed set of binary, choice or score questions and get back a probability for each option, either as raw answers or filled into a C# record. The idea is to let an app act on its own when the model is confident and hand off to a person otherwise. The catch: Microsoft says the API is experimental and its shape is expected to change, and OpenTelemetry and caching support are not available yet.
Source: [.NET Blog](https://devblogs.microsoft.com/dotnet/decisions-dotnet-preview/) (December 15), also in Dew Drop

## Run JavaScript inside .NET with a pure C# engine
Meziantou.Framework.JavaScriptEngine is an MIT-licensed package that runs JavaScript and ES modules in-process, using an ECMAScript engine written entirely in C# with no native dependencies. Limits on run time, statements, memory and recursion depth can be set for untrusted scripts, and built-ins have no `console`, `fetch` or file access unless you add them. Caveats from the author: an engine serves one thread at a time, Native AOT only interprets code, and the limits do not interrupt your own .NET functions, so full isolation needs a separate process.
Source: [Meziantou's blog](https://www.meziantou.net/exploring-meziantou-framework-running-javascript-in-dotnet.htm) (December 16)

## Also noted
- **Dew Drop #4814:** headline links include Entra ID in Aspire 17 (no secrets, no hard-coded redirect URIs) and OpenSilver 3.4; the page could not be rendered, so these come from the feed text only. [Dew Drop](https://alvinashcraft.com/2026/12/16/dew-drop-december-16-2026-4814/)
- **Seroter reading list #928:** Go changing its contribution policy for the AI era, among others. [Richard Seroter](https://seroter.com/2026/12/15/daily-reading-list-december-15-2026-928/)
