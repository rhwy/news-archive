---
title: "Dotnet News 2026-12-28"
created: 2026-12-28
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-28

## Singleton, scoped and transient: the pitfalls that bite in production
Khalid Abuhakmeh's explainer defaults to scoped services and keeps singletons for stateless or thread-safe, expensive-to-build services. The main trap is the captive dependency, a singleton holding a scoped service. `builder.Build()` throws on it in Development, but scope validation is off in Production unless you enable `ValidateScopes` and `ValidateOnBuild`. Transients injected into singletons are not flagged and quietly live as long as the singleton. Disposable transients resolved from the root provider pile up until shutdown, and a singleton that needs EF Core should use `IDbContextFactory<T>`, since `DbContext` is scoped and not thread-safe.
Source: [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/singleton-vs-scoped-vs-transient-aspnet-core/) (December 25), via .NET Ketchup

## Also noted
- **Visual Studio support incidents:** a Visual Studio blog post argues that temporary workarounds harden into architecture and points to the Technical Support incidents (four for Enterprise, two for Professional) included with eligible subscriptions. It is largely a promotion of that benefit. [Visual Studio Blog](https://devblogs.microsoft.com/visualstudio/the-workaround-that-outlived-the-problem/)
- **F# Weekly #52:** Sergey Tihonin's weekly F# roundup closes out the F# Advent Calendar. [F# Weekly](https://sergeytihon.com/2026/12/27/f-weekly-52-2026-f-advent-calendar-wraps-up/)

Little other .NET news appeared over the holiday weekend.
