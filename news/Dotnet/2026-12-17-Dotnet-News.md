---
title: "Dotnet News 2026-12-17"
created: 2026-12-17
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-17

## Per-customer SSO in ASP.NET Core without a redeploy
The article registers one OpenID Connect scheme per customer at runtime instead of calling `AddOpenIdConnect` once at startup. It uses `IAuthenticationSchemeProvider.TryAddScheme`, an `IConfigureNamedOptions<OpenIdConnectOptions>` that reads options from the database, and cache eviction through `IOptionsMonitorCache`. Catches: schemes and cached options live in process memory, so edits must be evicted on every instance, and a failed options build (for example during a database outage) may be cached. Login routing by email domain needs DNS proof of domain ownership, and the email domain in the provider's assertion must match the connection, or one customer's provider could assert users from another customer's domain. The author sells a commercial product built on this pattern, which launched on December 1 and has no production customers yet.
Source: [saas-infrastructure](https://saas-infrastructure.com/blog/per-customer-sso-aspnetcore-without-redeploy) (December 16, listed by title yesterday)

## Preparing a C# repository for AI coding agents: what the author's tests showed
The author ran a small experiment (five runs per model per variant, one repository, one task) and recommends enforcing rules in the build: warnings as errors, style checks during `dotnet build` and a banned-API analyzer whose messages say what to use instead. Keep `AGENTS.md` short and limited to rules no tool can check. A "do not copy this old code" label was read as "do not touch it", so 7 of 40 instruction-file runs left a shipping bug unfixed. Requiring an HTTP test for each new endpoint made runs about 1.3x (Sonnet) to 1.7x (Opus) more expensive. The author calls the results observations, not proof.
Source: [Trailhead](https://trailheadtechnology.com/preparing-your-c-repository-for-ai-assisted-development/) (December 16, listed by title yesterday)

## Chrome and Edge will distrust P-256 certificate authorities in 2027
A Telerik post says that from March 15, 2027 Chrome and Edge stop trusting certificates that chain to a CA with an ECDSA P-256 key, and Windows drops root trust for those CAs on February 23, 2027. It cites Google's estimate that these CAs sit behind about 25% of trusted web certificates. The leaf certificate can look fine while an intermediate triggers the warning, so check whole chains, remove pinned intermediates in apps and webhook receivers, and make sure renewal automation can issue P-384 or RSA-3072. The post has no .NET-specific guidance; the chain and pinning checks are the parts most likely to apply to a .NET estate. Verify details against Microsoft's documentation.
Source: [Telerik](https://www.telerik.com/blogs/post-quantum-cryptography-what-to-fix-before-march-2027) (December 16), via Dew Drop

## Shiny controls: frame and audio analyzers now work on video files as well as the camera
Analyzers that used to belong to `CameraView` now ship as separate packages and also run on `MediaElement` through the `Analyzer` and `AudioAnalyzer` properties. Video frames are supported on iOS, Mac Catalyst, macOS, Android and Blazor (which needs CORS); Windows and Linux are not supported yet. Packages cover barcodes, OCR, faces, motion and document parsing, plus `SpeechCaptionAnalyzer` with WebVTT export. A paused video is analyzed only once, and slow analyzers drop frames rather than stall playback. Ideas such as custom ONNX models are listed as future work only.
Source: [Shiny](https://www.shinylib.net/blog/2026/12/media-analysis/) (December 16), via Dew Drop

## Microsoft says unauthorized ONNX Runtime nightly wheels were published in November
Microsoft made the Foundry Local and ONNX Runtime repositories private on November 17 while it investigated, and says they were public again as of December 10. It found no evidence of unauthorized changes to main branches or official releases. Four unauthorized nightly wheels (1.33.0.dev20261116009, 1.33.0.dev20261116010, 1.33.0.dev20261117018 and 1.33.0.dev20261117024) reached the nightly feed; Microsoft found nothing malicious in them and has blocked them. Anyone who pulled them should replace them with an official release and clear lockfiles, CI logs, images, caches and mirrors, because blocking does not remove existing copies. Microsoft says no action is needed for official releases.
Source: [Foundry blog](https://devblogs.microsoft.com/foundry/foundry-local-repository-update/) (date not shown on the page; surfaced December 16), via Dew Drop

## Blazor `@key` keeps component state attached to the right data
A Telerik basics post shows a list of components that each hold random state. Without `@key`, removing the first item makes the remaining components inherit the first components' state. With `@key="employee"`, Blazor ties each component to its data object (objects compare by reference, ids by value). Keys are scoped to their parent. The author says the purpose is correctness, not speed, with a small overhead that was hard to measure on typical lists.
Source: [Telerik](https://www.telerik.com/blogs/blazor-basics-retaining-rendering-relationships-key-directive) (December 16), via Dew Drop

## Windows package deployment gets a priority hint
`PackageOperationPriority` (`Low`, `Normal`, `High`) can be set on `AddPackageOptions` or `StagePackageOptions` before calling `PackageManager.AddPackageByUriAsync` or `StagePackageByUriAsync`. It affects CPU, I/O, memory and power allocation, not queue position, and Windows may ignore it. Only Add and Stage are supported. The post does not list OS versions.
Source: [Inside MSIX](https://devblogs.microsoft.com/insidemsix/packageoperationpriority/) (December 16), via Dew Drop

## Also noted
- **Work IQ plugin for GitHub Copilot:** pulls Microsoft 365 requirements and conversations into Copilot CLI sessions through a remote MCP server. It needs Entra ID sign-in and tenant admin consent; no pricing or GA date is given. [Microsoft 365 Dev blog](https://devblogs.microsoft.com/microsoft365dev/github-copilot-meets-microsoft-iq/)
- **Copilot Fusion energy analysis:** see the AI note. [GitHub blog](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/)
- **Kotlin Long-Term Security Support:** JetBrains headline only (page could not be read). [JetBrains](https://blog.jetbrains.com/kotlin/2026/12/introducing-kotlin-long-term-security-support/)
- **Meziantou JavaScript engine:** covered yesterday; it was still in this window's feed. [Meziantou](https://www.meziantou.net/exploring-meziantou-framework-running-javascript-in-dotnet.htm)
- **Visual Studio 2026 18.13.1** and **GitHub Copilot CLI 1.0.127** releases were listed by Dew Drop. [VS notes](https://learn.microsoft.com/visualstudio/releases/2026/release-notes#18.13.1), [Copilot CLI](https://github.com/github/copilot-cli/releases/tag/v1.0.127)

## Feed status
Checked 7 .NET feeds. Dotnet Ketchup failed (HTTP 522, no fallback). The .NET Blog and Andrew Lock had no new items, and Dew Drop's December 16 issue was the latest available, so most stories come from its roundup links (8+ articles opened; the JetBrains page returned 403). Items: 7 .NET sections and 5 also-noted.
