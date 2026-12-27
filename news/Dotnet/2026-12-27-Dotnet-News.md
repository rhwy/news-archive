---
title: "Dotnet News 2026-12-27"
created: 2026-12-27
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-27

## CameraView v9 adds QR scanning and photo and preview effects to .NET MAUI
The `CommunityToolkit.Maui.Camera` 9.0.0 package adds three extension points to CameraView: a `Scenario` for live QR scanning or native camera hooks, a `PhotoEffect` for still captures, and a `PreviewEffect` that changes only the viewfinder. It needs `Microsoft.Maui.Controls` 11.0.10 or later, because an older 11.0.0 reference makes NuGet restore fail with `NU1605`. Preview effects don't change saved photos, aren't available on Windows or Android before 12, and pause during video recording on some platforms, so read the breaking changes before upgrading.
Source: [.NET Blog](https://devblogs.microsoft.com/dotnet/whats-new-in-cameraview-v9/) (December 21), via .NET Ketchup

## Fixing CS0618 "member is obsolete" after a .NET upgrade
Khalid Abuhakmeh explains that CS0618 appears when code calls a member marked `[Obsolete]`, often right after raising the target framework. The real fix is to switch to the replacement named in the warning message. If you can't yet, suppress that single call with `#pragma warning disable CS0618` and restore it afterwards, rather than a project-wide `NoWarn`. APIs that report a `SYSLIB` ID must be suppressed by that ID, and CS0619 is an error that has to be fixed.
Source: [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/fix-cs0618-member-is-obsolete/) (December 22), via .NET Ketchup

## Also noted
- **MAUI in the browser:** a video asks whether an existing .NET MAUI app can run in a browser without being rewritten. [YouTube](https://www.youtube.com/watch?v=wkpGBgaOCo8)
- **Minimum NuGet package age:** a short video shows how to use a minimum package age setting to reduce supply-chain risk in .NET projects. [YouTube](https://www.youtube.com/watch?v=LuYnFBEwICs)
