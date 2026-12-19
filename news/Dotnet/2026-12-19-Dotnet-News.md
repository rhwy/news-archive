---
title: "Dotnet News 2026-12-19"
created: 2026-12-19
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-19

## cs-linux runs a Linux kernel translated to C# inside your .NET process
cs-linux is a library and `cslinux` command that boots a Linux kernel (a WebAssembly build with an emulated arm64 CPU, translated to C# with wasm2cs) inside your own process. Linux programs and OCI images then run with no daemon, root or hypervisor, and the machine reaches the host only through what its `MachineConfig` grants (directory mounts, network rules, host-delegate programs). It needs the .NET 11 SDK. Catches: computation is many times slower than on the host, images need a linux/arm64 variant, `docker build` is not supported and the image's program is not process 1.
Source: [GitHub: guitarrapc/cs-linux](https://github.com/guitarrapc/cs-linux), via Dew Drop

## WSL gets a container CLI and a C# API for Linux containers
WSL 2.9.3 or later ships `wslc.exe`, a Docker-like CLI (`wslc run`, `wslc image ls`, `wslc container ps`). Windows apps can also drive Linux containers through the `Microsoft.WSL.Containers` NuGet package: create a `Session`, pull an image, create a `Container` and read its `Process` output through events. The docs list stdin/stdout, file and network mounts and GPU access. The C++/WinRT projection is in preview and may have breaking changes.
Source: [Microsoft Learn](https://learn.microsoft.com/windows/wsl/wsl-container) (docs page last updated October 16), via Dew Drop

## Fable 6 beta brings F# 11 support and faster generated code
Fable compiles F# to JavaScript, TypeScript and other targets. The beta adds F# 11 support and says generated code is faster, especially for 64-bit integers, record and union equality and common library functions, with behavior closer to .NET. Install with `dotnet tool install fable --prerelease`; it is still a net10.0 tool. Catches: `FABLE_COMPILER_5` becomes `FABLE_COMPILER_6`, plugins must set a new `ReturnType` field, precompiled libraries must be rebuilt, some results now differ and `Fable.AST` may still change.
Source: [Fable](https://fable.io/blog/2026/2026-12-17-Fable_6_beta.html) (December 17), via Dew Drop

## TypeScript 7.1 is stable
The release adds import attributes in ambient module declarations, source phase imports and a stable `es2026` target. A reorganized API offers entry points such as `typescript/sync` and `typescript/fs`, and content mappers let tools like Vue, Astro and CSS Modules work with TypeScript; a WebAssembly build is experimental. The team's own `--noEmit` benchmarks show builds 1.2x to 2.2x faster and memory 27% to 49% lower than 7.0. Stricter checks for distributive type parameters in conditional types and DOM `lib.d.ts` updates may need code changes.
Source: [TypeScript blog](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/) (December 2026), via Dew Drop

## Visual Studio 2026 18.13.2 is a bug-fix release
Released December 16, it fixes repeated NuGet credential prompts for JFrog Artifactory, an IncrediBuild installer signature error (0x80096004), Hot Reload problems when debugging hosted Blazor WebAssembly apps, memory growth during Copilot Chat Markdown streaming in Agent mode with BYOM endpoints, and a Python workload crash when files in an open project are renamed or moved. The 18.13.2 notes list no security advisories; the IIS Express fix for CVE-2026-105519 is in 18.13.1.
Source: [Microsoft Learn](https://learn.microsoft.com/visualstudio/releases/2026/release-notes#18.13.2) (December 16), via Dew Drop

## WinUI "100% native" apps team loses its architect
Windows Latest reports Partner Architect Rudy Huyn, who formed the team in March to build native Windows 11 apps, is leaving through a Voluntary Exit Offer announced December 15. Microsoft has not said what happens to the team, and nothing suggests the project is cancelled. The article's author argues Outlook, Teams, Copilot and Weather still rely on WebView2 or web technology. This is commentary, so treat the "brain drain" framing as the author's opinion.
Source: [Windows Latest](https://www.windowslatest.com/2026/12/17/microsoft-is-betting-on-winui-but-windows-11s-100-native-apps-team-is-losing-the-architect-who-built-it-just-nine-months-in/) (December 17), via Dew Drop

## Also noted
- **Fix NETSDK1045:** Khalid Abuhakmeh on the "current .NET SDK does not support targeting" error; headline only, not opened. [Khalid Abuhakmeh](https://khalidabuhakmeh.com/posts/fix-netsdk1045-current-dotnet-sdk-does-not-support-targeting/)
- **Mobile Live Studio with .NET MAUI:** a VisioForge guide to camera, picture-in-picture, recording and RTMP streaming on Android and iOS; vendor documentation, not opened. [VisioForge](https://www.visioforge.com/help/docs/dotnet/mediablocks/Guides/live-video-compositor-maui-csharp/)
- **SSMS 22.13.2 and Visual Studio 2026 Insiders 12515.351:** release notes listed by Dew Drop; not opened. [SSMS](https://learn.microsoft.com/ssms/release-notes-22#22.13.2)
- **Playwright v1.66.1 and TeamCity 2026.3.1:** bug-fix releases; headlines only. [Playwright](https://github.com/microsoft/playwright/releases/tag/v1.66.1)
- **Syncfusion Essential Studio 2026 Volume 4:** vendor post on an AI SDK, WebGL charts and new UI controls; headline only. [Syncfusion](https://www.syncfusion.com/blogs/post/syncfusion-essential-studio-2026-vol-4)

## Feed status
Checked 7 .NET feeds. The .NET Blog, Andrew Lock and Meziantou had no new items. Dotnet Ketchup (week 51 page read), Dew Drop and Seroter had items; the Dew Drop page itself was not read, its links were. Roundup links opened: 8. Items: 6 .NET sections and 5 also-noted.
