---
title: "Dotnet News 2026-12-22"
created: 2026-12-22
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-22

## CameraView v9 adds frame analysis and live viewfinder effects for .NET MAUI
CommunityToolkit.Maui.Camera 9.0.0 introduces "scenarios" that run during the live camera session. A frame-analysis scenario hands frames to a shared C# callback (useful for QR scanning), and a platform scenario attaches to native pipelines (CameraX, AVFoundation, Windows media frame readers). It also adds photo effects, such as resizing or watermarking a capture before your app receives it, and preview effects that change only the viewfinder. The catch: it needs `Microsoft.Maui.Controls` 11.0.10 or later, and older pins such as 11.0.0 can fail restore with NU1605.
Source: [.NET Blog](https://devblogs.microsoft.com/dotnet/whats-new-in-cameraview-v9/) (December 21)

## Retrying a SERIALIZABLE transaction in EF Core only helps if the whole unit of work repeats
A test on PostgreSQL 17 had 20 handlers reserving stock on one row. At READ COMMITTED, all commits succeeded but 19 reservations were lost. At REPEATABLE READ or SERIALIZABLE without retries, 19 failed with SQLSTATE 40001. With the whole unit (read, decide, write, commit) inside `strategy.ExecuteAsync`, all 20 succeeded, at the cost of 38 to 43 retries and about four seconds of backoff. Retrying only the write replayed a stale value and still lost 19 reservations. The author's advice is to prefer an atomic update with the rule in the `WHERE` clause. The test used a single hot row and did not cover write skew or `SELECT ... FOR UPDATE`.
Source: [Reliable Backend](https://hunggithubuser.github.io/reliable-backend/blog/ef-core-serializable-repeatable-read-40001-retry-postgresql.html) (December 2026), via Dew Drop

## MassTransit's EF Core inbox deduplicates by message ID and only inside a time window
In a test with MassTransit 8.5.13, RabbitMQ 4.1 and PostgreSQL 17, duplicates with the same `MessageId` were dropped inside the window. After cleanup removed the row (3 seconds in the test, 30 minutes by default), the same ID ran the consumer again and produced a duplicate shipment and email. A new `MessageId` for the same order counts as a new message. `ReceiveCount` is not a delivery count. The author suggests setting `DuplicateDetectionWindow` from your real redelivery horizon and adding a business-key unique constraint for work that must happen once. Parallel duplicates and the bus outbox were not tested.
Source: [Reliable Backend](https://hunggithubuser.github.io/reliable-backend/blog/masstransit-ef-core-inbox-duplicate-detection-window-dotnet.html) (December 2026), via Dew Drop

## Couchbase EF Core provider 2.0 targets .NET 10 and adds owned types, transactions and CAS concurrency
Version 2.0 requires .NET 10 and EF Core 10, and was still in beta when the post was written, with general availability expected soon. New features include `OwnsOne`/`OwnsMany` stored inside the parent document, `Include`/`ThenInclude` joins in SQL++, transactions with savepoints, optimistic concurrency through a CAS property, and per-query consistency options. Upgrading from 1.x changes the default document key format (a `Legacy` option keeps old keys readable), and table splitting and TPT inheritance now fail at model build.
Source: [Jeffry Morris](https://jeffrymorris.net/2026/12/19/whats-new-in-couchbase-ef-core-provider-2-0-0/) (December 19)

## Use Roslyn analyzers to catch the usual mistakes in AI-generated C#
Trailhead's article argues that generated C# often looks clean but hides familiar problems, and that build-time rules are a cheaper check than review. It lists rules for `async void`, blocking on `.Result`, missing `CancellationToken` forwarding, swallowed exceptions, `throw ex;`, string-interpolated log messages and SQL built by concatenation. Banned-API entries cover `new HttpClient()` and `DateTime.Now`, and a custom analyzer can enforce team conventions. It suggests pinning `AnalysisLevel` and rolling rules out one per pull request. Clear diagnostic messages also let agents fix their own code.
Source: [Trailhead Technology](https://trailheadtechnology.com/flag-common-mistakes-in-ai-generated-c-with-roslyn/) (December 2026), via Dew Drop

## Windows adds post-quantum algorithms and Edge turns on hybrid key exchange
Microsoft says Windows 11 24H2 and later and Windows Server 2025 natively support ML-KEM and ML-DSA through CNG, with TLS 1.3 hybrid and pure post-quantum key exchange. Edge 147 enables hybrid post-quantum key agreement by default. Windows Server 2025 Active Directory Certificate Services can issue post-quantum certificates for testing in private PKI. The post sets no compliance deadlines and recommends starting with hybrid TLS 1.3. .NET-relevant effect: services that terminate TLS on Windows may see different handshakes, so test your clients.
Source: [Windows Experience Blog](https://blogs.windows.com/windowsexperience/2026/12/18/moving-to-post-quantum-cryptography-with-windows/) (December 18), via Dew Drop

## Hanselman: "there's room for more than one language" as Microsoft's rewrites go to Rust and Go
After developer complaints that Microsoft's big rewrites go to Rust and Go, Scott Hanselman pointed to C# in Xbox CLI and Bing. Windows Latest reports that GitHub moved its Copilot agent runtime from TypeScript to Rust, so no C# code was lost. It adds that Stephen Toub measured Native AOT C# and Rust as roughly equal there, and that GitHub chose Rust mainly because more of its engineers know it. The article cites the 2026 Stack Overflow survey: C# 27.1%, Rust 18%, Go 16.5%. This is a press report of comments, not a Microsoft roadmap.
Source: [Windows Latest](https://www.windowslatest.com/2026/12/21/a-ton-of-the-planet-runs-c-counters-a-microsoft-vp-but-rust-gets-the-big-rewrites-and-teams-and-outlook-are-still-web-apps-on-windows/) (December 21), via Dew Drop

## Also noted
- **Meziantou.Framework.HtmlToMarkdown:** an MIT package with `HtmlToMarkdown.Convert(html)` and options for heading, emphasis and code-block style. It is not a sanitizer, so clean untrusted HTML first. [Meziantou's blog](https://www.meziantou.net/convert-html-to-markdown-in-dotnet-with-meziantou-framework-htmltomarkdown.htm)
- **Zero C#:** a pre-1.0 toolchain on the bflat compiler that builds C# and F# into tiny native binaries with no runtime or GC (12 KB Hello World). Many features are experimental. [GitHub](https://github.com/OnurGumus/zero-csharp)
- **ASP.NET machine keys at rest:** `aspnet_regiis -pef "system.web/machineKey"` encrypts explicit machine keys in `web.config`. It applies to ASP.NET on .NET Framework, not ASP.NET Core, and web farms need an exportable RSA key container. [Microsoft IIS Support](https://techcommunity.microsoft.com/t5/iis-support-blog/at-rest-encryption-of-asp-net-machine-keys/ba-p/4583394)
