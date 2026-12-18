---
title: "Dotnet News 2026-12-18"
created: 2026-12-18
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-18

## Microsoft.Extensions.AI adds an experimental `IDecisionClient`
`IDecisionClient` lets you ask a decision model to pick among options you define and get a probability for each. You describe a question with `DecisionDefinition<T>` (choice, binary or score), call `GetDecisionAsync` and read a typed `response.Result`. It ships in the `Microsoft.Extensions.AI` 11.1.0 packages and the authors expect the shape to change. Catches: models may refuse a question (the typed API throws `DecisionUnansweredException`), some providers do not accept images, probabilities are not guarantees, and there is no built-in OpenTelemetry or caching yet.
Source: [.NET Blog](https://devblogs.microsoft.com/dotnet/decisions-dotnet-preview/) (December 15), via .NET Ketchup

## Meziantou.Framework.WasmEngine runs WebAssembly modules in pure C#
The MIT-licensed library runs WebAssembly modules inside a .NET app with an engine written entirely in C#, so there is no native binary to ship. A `WasmRuntime` compiles module bytes or WAT text, and you call exports and read memory through `GetFunction`, `GetMemory` and `Call`, with host functions as imports. Sandboxing options include a cancellation-based interrupt, a memory cap and `WasmTrapException` for traps. It targets .NET 10 or later and runs code interpreted, so expect it to be slower than native; browser WebAssembly needs a separate package.
Source: [Meziantou](https://www.meziantou.net/exploring-meziantou-framework-running-webassembly-modules-in-dotnet.htm) (December 17)

## OpenSilver 3.4 brings WPF apps to the browser
OpenSilver is an open-source framework that renders WPF apps as real HTML rather than to a canvas. Version 3.4 adds over 100 WPF APIs and supports .NET 11, C# 15 and Visual Studio 2026. Thurrott reports about 99% API compatibility with Silverlight but only 70%+ with WPF, and Win32, P/Invoke and native interop code cannot run on the web, so migrations will need adjustments.
Source: [Thurrott](https://www.thurrott.com/dev/344978/opensilver-brings-wpf-to-the-web) (December 2026), via Dew Drop

## Wolverine 7: tests can now control the clock for scheduled messages
Wolverine 7 lets tests register a `TimeProvider` that the tracked session can advance. `PlayScheduledMessagesAsync()` accepts `advanceBy:` and plays only the messages due in that window, so a polling saga can be tested step by step rather than firing every timeout at once. Played messages go through their local queue, so retries, dead lettering and saga compensation apply. `playInline: true` restores the 6.x behavior.
Source: [Jeremy Miller](https://jeremydmiller.com/2026/12/16/testing-scheduled-message-delivery-with-wolverine-7/) (December 16), via Dew Drop

## nopCommerce privilege escalation through customer import (CVE-2026-154389)
In nopCommerce 4.70.0 through 5.00.2, `ImportCustomersFromXlsxAsync` does not check that the caller is an administrator. A staff user with customer-import permission can upload a crafted .xlsx file to change administrator accounts or assign the Administrators role, gaining full store control. The article points to upstream commits f4a41ef and 02e7fb4 (issue #8544). Apply the fix or upgrade, review who holds import permission, and check Administrators role membership for unexpected changes.
Source: [C# Corner](https://www.c-sharpcorner.com/article/fixing-bulk-excel-import-privilege-escalation-in-asp-net-core-nopcommerce-anatomy-of-cve-2026-154389) (December 2026), via Dew Drop

## Which Foundry agent type to pick, according to Microsoft
A Microsoft post says to use a Foundry prompt agent when the agent is just instructions plus tools, because Foundry runs the loop with lower cost and latency. The Copilot harness option (public preview) fits agents that also need reusable skills, a sandbox for files and commands, sub-agents or managed context for long jobs. Choose a hosted agent when you need your own framework (Microsoft Agent Framework, LangGraph), explicit workflows or full control of the loop. This is vendor guidance.
Source: [Microsoft Command Line](https://commandline.microsoft.com/foundry-prompt-agents-when-to-use-vs-copilot-harness-or-hosted-agent/) (December 2026), via Dew Drop

## A vendor benchmark of background job engines on .NET 11 (read with care)
The UkrGuru repository compares its own WJb v2 with Quartz.NET and Hangfire, all in memory, on one Windows 11 machine. For 10,000 enqueued jobs it reports 4.1 ms for WJb, 69 ms for Quartz.NET and 959 ms for Hangfire, and a Native AOT cold start of 13 ms against 87 ms and 120 ms (JIT) for Quartz.NET and Hangfire. Only in-memory dispatch is measured, not durable storage, the cold-start sample is five runs, and Hangfire's memory storage serializes arguments, so the gap is partly by design.
Source: [UkrGuru/WJb.v2.Demo](https://github.com/UkrGuru/WJb.v2.Demo/tree/main/src/Articles/02.Benchmarks.Comparison) (December 2026), via Dew Drop

## Also noted
- **DatAInsights Composer:** Telerik's AI component that generates charts, grids and gauges from plain-language prompts in KendoReact and Telerik UI for Blazor; needs a subscription and your own AI service, and only prompts and dataset metadata are sent to the model. Vendor announcement. [Telerik](https://www.telerik.com/blogs/from-prompts-to-visualizations-introducing-datainsights-composer-react-blazor)
- **GitHub Copilot evals:** GitHub advises turning a recurring task's success criteria into an eval with test cases and graders, rerunning it several times, and comparing models on quality, speed, tokens and cost. [GitHub blog](https://blog.github.com/ai-and-ml/github-copilot/how-to-use-evals-to-make-github-copilot-more-effective/)
- **3D studio planner with the Copilot app:** James Montemagno built a Three.js room planner with Python and Blender models; the demo is private for now. [Montemagno](https://montemagno.com/building-a-3d-studio-planner-with-the-copilot-app/)
- **GitHub Agent Host Protocol:** open protocol for continuing agent sessions across devices, with a .NET client library (see the AI note). [InfoQ](https://www.infoq.com/news/2026/12/github-agent-host-protocol/)
- **Single-file C# app plays sounds:** `dotnet run ding.cs` example. [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/play-sounds-from-a-single-file-csharp-app/)
- **Headline only (not opened):** C# 15 feature overview on dev.to (page returned 404), Windows Weekly's IIS vulnerability item, and PowerToys 0.103.3 release preview. [PowerToys](https://github.com/microsoft/PowerToys/releases/tag/v0.103.3501)

## Feed status
Checked 7 .NET feeds. The .NET Blog and Andrew Lock had no new items; Meziantou, Dotnet Ketchup (recovered this run), Dew Drop and Seroter did. Roundup links opened: 14 (one returned 404, one page was a services page with no benchmark content and was dropped). Items: 7 .NET sections and 6 also-noted.
