---
title: "Dotnet News 2026-12-25"
created: 2026-12-25
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-25

## Aspire's Gen AI trace view shows what a four-agent C# swarm really does
El Bruno used the Aspire dashboard to inspect a four-agent swarm built with Microsoft Agent Framework, after first fixing missing instrumentation. One run on Microsoft Foundry made 21 model calls over 8 turns and used 44,995 tokens, with 75.2% of input tokens served from cache. Model spans added up to 77 seconds inside a 45-second run because agent calls overlapped. Catches: it is a single run, not a benchmark, cached tokens are not a direct cost saving, and capturing prompts and tool arguments is off by default because it can expose sensitive data.
Source: [El Bruno](https://brunocapuano.wordpress.com/2026/12/23/ai-agent-swarm-aspire-genai-traces-dotnet/) (December 23), via Dew Drop

## CameraView v9 for .NET MAUI adds frame analysis and photo and preview effects
The MAUI Community Toolkit control gets three extension points: scenarios that analyze live frames (for example QR scanning), photo effects for still captures, and preview effects that change the viewfinder without touching saved images. Scenarios cover Android (CameraX), iOS and Mac Catalyst (AVFoundation) and Windows (MediaFrameReader). Upgrading needs Microsoft.Maui.Controls 11.0.10 or later to avoid NU1605 restore errors. Frame analysis pauses during video recording on Android and iOS 15, and a preview filter does not appear in the saved photo unless you add a matching photo effect.
Source: [.NET Blog](https://devblogs.microsoft.com/dotnet/whats-new-in-cameraview-v9/) (December), via .NET Ketchup

## Akka.Durable is a prototype for durable workflows on Akka.NET
Aaron Stannard's library pairs pure decision functions with typed effects that run through a built-in outbox, so work is not lost if a process crashes. It is not an official Akka.NET project: the NuGet package is `Aaron.Akka.Durable` 0.2.0-beta.4 and breaking changes are expected. It needs Akka.NET 1.6, which Petabridge expects around January 2027. F# projects need a small C# project to generate the serializer, and the C# union types it uses need C# 15. Petabridge says Sdkbin already runs it in production.
Source: [Petabridge](https://petabridge.com/blog/akka-durable-fsharp/) (December 23), via Dew Drop

## Syncfusion's Blazor 2026 Volume 4 leans on AI and a faster DataGrid
Syncfusion says the release adds an AI SDK for assistants that work with app data, with seven AI providers, tool calling and human approval for sensitive actions. A2UI for Blazor (preview) lets compatible AI agents render Blazor components such as DataGrid and Chart. New Docking Layout, Form Renderer and 3D Circular Chart are previews, while Sunburst Chart is production-ready. Syncfusion claims DataGrid operations up to 5.3 times faster, and says the release supports .NET 11. All figures are the vendor's.
Source: [Syncfusion](https://www.syncfusion.com/blogs/post/whats-new-in-blazor-2026-volume-4) (December), via Dew Drop

## A custom Aspire dashboard resource can change app settings without a restart
Bart Wullems built a "Settings" resource that shows and edits his demo's settings, such as agent runtime, model route and fault switches. A settings store merges the AppHost configuration with dashboard overrides and writes a JSON file that services reload through .NET configuration. It is meant for local run mode only: publishing turns settings into environment variables. Services must also opt in to reacting to changes.
Source: [Bart Wullems](https://bartwullems.blogspot.com/2026/12/building-live-configuration-resource.html) (December), via Dew Drop

## C# unions: a Christmas explainer on why they exist
Johan Smarius explains that a union wraps several distinct types so one list can hold, say, a book, an album or a clothing item. Their main payoff is in switch expressions: the compiler flags unhandled cases, which a marker interface cannot do. By default a missing case is a warning rather than an error, though you can treat warnings as errors. The post says unions arrived in C# 15 and does not say whether that is preview or shipped.
Source: [Johan Smarius](https://www.johansmarius.dev/2026/12/the-why-of-unions-in-c-christmas-edition.html) (December), via Dew Drop

## Also noted
- **CS0618 after an upgrade:** switch to the replacement API the message names, or suppress a single line with `#pragma warning disable/restore`; CS0619 is an error and must be fixed. [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/fix-cs0618-member-is-obsolete/)
- **Minimum NuGet package age:** a video on using it to protect .NET apps. [IAmTimCorey](https://www.youtube.com/watch?v=LuYnFBEwICs)
- **MAUI in the browser:** a video asking whether a MAUI app can run in a browser without a rewrite. [YouTube](http://www.youtube.com/watch?v=wkpGBgaOCo8)
