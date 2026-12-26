---
title: "Dotnet News 2026-12-26"
created: 2026-12-26
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-26

## Singleton, scoped or transient: the captive dependency trap
Khalid Abuhakmeh explains the three ASP.NET Core service lifetimes and advises registering a service as scoped when unsure. The main catch is the captive dependency: a singleton that takes a scoped service keeps the first instance forever. ASP.NET Core validates this at startup only in Development by default, so the bug can reach Production unnoticed. He also notes that a transient `IDisposable` resolved from the root provider is held until shutdown, and that singletons must be thread-safe.
Source: [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/singleton-vs-scoped-vs-transient-aspnet-core/) (December 25), via .NET Ketchup

## Also noted
- **Visual Studio support benefit:** a Visual Studio marketing post argues that temporary workarounds tend to become permanent, and points to the Technical Support benefit in eligible subscriptions, which covers qualifying break-fix issues in non-production environments. [Visual Studio Blog](https://devblogs.microsoft.com/visualstudio/the-workaround-that-outlived-the-problem/)
