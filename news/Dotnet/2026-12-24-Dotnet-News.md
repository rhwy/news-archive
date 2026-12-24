---
title: "Dotnet News 2026-12-24"
created: 2026-12-24
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-24

## Meziantou.Framework.NodeJs lets C# call npm packages directly
Gérald Barré's MIT-licensed NuGet package starts a Node.js process, keeps it running and returns results as .NET types. The post's example calls the Terser minifier from C#. You can call module exports, evaluate short scripts, keep JavaScript objects alive and expose .NET delegates to JavaScript. Catches: `node` must be on the PATH, hosts start slowly so you should reuse them, and the code runs with your app's permissions. It is not a sandbox, and module names or code should never be built from user input.
Source: [Meziantou's blog](https://www.meziantou.net/exploring-meziantou-framework-calling-node-js-from-dotnet.htm) (December 23)

## Critical V8 use-after-free in Node.js 26 matters for .NET shops that run Node tooling
Microsoft describes CVE-2026-143945 (CVSS 9.8), a use-after-free in the JSON parser of V8 14.6. Malformed, deeply nested JSON can corrupt memory even when the error is caught. The main impact is denial of service, and remote code execution is possible under specific conditions. Microsoft has seen no exploitation. Affected: Node.js 26 through 26.15.0 and 27 alpha builds up to 27.0.0-alpha.0.3.0. Fix: update to 26.15.1 or later, restart every process and rebuild containers. A WAF or reverse proxy does not prevent the crashes.
Source: [Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/) (December 22), via Dew Drop

## RabbitMQ.Client 7: an async handler that throws can silently stall your consumer
A write-up says that if an async consumer throws without acking, nacking or rejecting, the message stays unacknowledged. It is not retried or dead-lettered, and the exception only reaches `CallbackExceptionAsync`. With prefetch 1 the consumer stops receiving messages and shows no error until the channel closes or the consumer timeout fires. The recommended fix is to catch exceptions in the handler and settle the message on every path, nack with `requeue: false` plus a dead-letter exchange, and alert when unacked stays above zero while ready is zero.
Source: [Reliable Backend](https://hunggithubuser.github.io/reliable-backend/blog/rabbitmq-async-consumer-exception-unacked-dotnet.html) (December 2026), via Dew Drop

## PowerToys 0.103 focuses on reliability and loads only enabled utilities
Microsoft says it fixed more than two dozen crashes and hangs and moved more of the suite to WinUI 3 and .NET 11. Command Palette search now covers indexed files, Windows Settings and PowerToys commands, and it gets a tray menu with pinned actions. Advanced Paste adds "Paste as .jpg" with adjustable quality, and Workspaces gets a new editor and a command-line tool. Microsoft Store installs may not see the update yet, and Mouse Without Borders needs matching versions on all PCs.
Source: [Windows Command Line blog](https://devblogs.microsoft.com/commandline/powertoys-0-103-is-here-a-big-reliability-push-a-command-palette-tray-menu-and-paste-as-jpg/) (December 2026), via Dew Drop

## WinAppCLI 0.9 adds experimental DevTools and hot reload for Microsoft.UI.Reactor
`winapp run --watch` applies C# edits live, and DevTools can inspect components, read and set their state and link them to source lines. A new `winapp ask` command searches local WinUI samples and Microsoft Learn, and `winapp perf analyze` shows window response-delay timelines. Packaged apps can be profiled without Administrator rights. The DevTools and hot reload features are marked experimental.
Source: [Windows Developer Blog](https://devblogs.microsoft.com/ifdef-windows/winappcli-0-9-release-reactor-devtools/) (December 2026), via Dew Drop

## Azure DevOps Server: getting Visual Studio 2026 builds working
Bart Wullems hit failing on-premises builds after removing the .NET 8 and 9 SDKs: the stock VSBuild task did not support Visual Studio 2026. Upgrading the server was too risky, since only a release candidate existed. He overwrote the built-in task with a newer version from Jesse Houwing's azure-pipelines-tasks-zips project. Catch: this changes the task for every user of the server, so test first and recheck after server upgrades.
Source: [Bart Wullems](https://bartwullems.blogspot.com/2026/12/visual-studio-2026-builds-on-azure.html) (December 2026), via Dew Drop

## Also noted
- **Source generators primer:** Duende explains `IIncrementalGenerator`, with a walkthrough and warnings about build time and silent attribute-name typos. [Duende](https://duendesoftware.com/blog/csharp-source-generators)
- **Blazor CascadingValueSource:** Telerik presents it as a lower-level, performance-oriented alternative to `CascadingValue` for theming, auth state or culture; the speed benefit is claimed, not measured. [Telerik](https://www.telerik.com/blogs/blazor-basics-performance-optimization-using-cascadingvaluesource)
- **NativeAOT and the Windows thread pool:** a post on where 20 ms went in a NativeAOT app (page could not be read here). [mostlylucid](https://www.mostlylucid.net/blog/nativeaot-jit-and-the-windows-thread-pool)
- **Transactional outbox and inbox in .NET:** pattern walkthrough from Trailhead. [Trailhead](https://trailheadtechnology.com/transactional-outbox-and-inbox-patterns-in-net/)
