---
title: "Dotnet News 2026-12-23"
created: 2026-12-23
description: "Daily dotnet news roundup"
tags:
  - news
  - dotnet
---

# Dotnet News — 2026-12-23

## C# 15 and .NET 11 tour: union types, closed hierarchies and runtime async
Seb Nilsson's walkthrough says union types and closed hierarchies ship with C# 15 and .NET 11, so a `switch` gets a compiler warning when a case is missing. Other additions are constructor arguments in collection expressions, a LINQ `FullJoin`, extension indexers, `Process.RunAndCaptureTextAsync` and JSON Lines output from `System.Text.Json`. Runtime Async is still a preview feature for application code; the one microbenchmark cited drops a call from 254 ns to 117 ns. Catches: `FullJoin` fills the missing side with `default` (so `0` for an `int`), and JSON Lines needs `topLevelValues: true`.
Source: [Seb Nilsson](https://sebnilsson.com/blog/whats-new-in-dotnet-11-and-csharp-15) (December 21), via Dew Drop

## Lamar 17 follows Microsoft's DI specification and targets .NET 10 and 11
Jeremy Miller calls Lamar 17.0.0 a "mild reboot". It runs Microsoft's `IServiceProvider` specification tests on every build, supports keyed services with real object keys, and no longer disposes objects it did not create. His benchmarks show scoped resolution falling from 10.1 ns to 4.0 ns. The catch: code that relied on Lamar's old keyed-service behavior needs changes, and teams on .NET 8 or 9 should stay on Lamar 16. He recommends the built-in container for new apps.
Source: [Jeremy D. Miller](https://jeremydmiller.com/2026/12/21/a-mild-reboot-of-lamar-for-net-ioc/) (December 21), via Dew Drop

## Semantic search with pgvector and EF Core, using local embeddings
Giorgi's C# Advent Calendar post stores headline embeddings in PostgreSQL and orders results by `CosineDistance`, which EF Core translates to pgvector's `<=>`. Embeddings come through `Microsoft.Extensions.AI`'s `IEmbeddingGenerator`, with EmbeddingGemma running locally via ONNX. An HNSW index took queries from 300–350 ms to about 1 ms over 53,110 headlines, with 98.9% recall in his test. Catches: without a distance threshold the query always returns the requested number of rows, changing models means re-embedding everything, and iterative scans need pgvector 0.8.0 or later. Timings come from one laptop.
Source: [giorgi.dev](https://www.giorgi.dev/database/semantic-search-postgresql-pgvector-entity-framework/) (December 22), via Dew Drop

## Azure Functions Hosted Skills: write a prompt instead of an event handler
Microsoft's preview lets you define a function as a Markdown `.agent.md` file. The runtime handles the trigger and passes the event data to an LLM of your choice, which can call your business logic exposed as MCP tools. The example triages support tickets from a storage queue. The post stresses that code must still enforce policy and authorization, tools that change data should be safe to retry, and you need LLM access even to run it locally.
Source: [Microsoft Developer Blog](https://developer.microsoft.com/blog/azure-functions-hosted-skills/) (December 21), via Dew Drop

## Cosmos DB emulator gets database branching in preview
The Linux-based vNext emulator can now seal a loaded dataset and fork writable copy-on-write branches, each with its own endpoint, so parallel coding agents do not corrupt each other's test data. Limits: four active branches and five generations per session, no merging, data deleted when the session closes, and it works on the emulator only. Microsoft advises running it on a trusted machine or disposable CI runner because the appliance needs a privileged container.
Source: [Azure Cosmos DB blog](https://devblogs.microsoft.com/cosmosdb/announcing-database-branching-for-the-azure-cosmos-db-emulator-in-public-preview/) (December 17), via Dew Drop

## Microsoft Graph PowerShell interactive sign-in changes on February 23, 2027
Microsoft will enforce a form_post response so authorization codes stay out of localhost URLs. Anyone on Microsoft Graph PowerShell 2.36.0 or earlier who signs in through a browser with the default app will fail to get a token after enforcement. The fix is to update to 2.37.0 or later (`Update-Module Microsoft.Graph`) and test your scripts. Windows brokered sign-in, device code, app-only auth and custom app registrations are not directly affected.
Source: [Microsoft 365 Developer Blog](https://devblogs.microsoft.com/microsoft365dev/upcoming-security-change-to-microsoft-graph-powershell-interactive-sign-in/) (December 2026), via Dew Drop

## ElBruno.MAF.Swarm: a shared blackboard for Microsoft Agent Framework agents
A new 0.1.0 library lets agents post messages and tasks to an in-memory blackboard, with a Blazor dashboard and Aspire sample. You supply the coordinator and every agent. Defaults are 4 concurrent agents, 50 turns and a 5-minute timeout. The author's 42-to-21 model-call comparison comes from a single run, and he notes that one agent is often enough.
Source: [Bruno Capuano](https://brunocapuano.wordpress.com/2026/12/21/ai-agent-swarm-dotnet-microsoft-agent-framework/) (December 21), via Dew Drop

## Also noted
- **Dew Drop and Ketchup:** the .NET Ketchup week 52 list includes a guide to fixing CS0618 "obsolete" warnings after an upgrade and a video on minimum NuGet package age. [Fix CS0618](https://khalidabuhakmeh.com/posts/fix-cs0618-member-is-obsolete/)
- **Windows PowerToys:** release v0.103.3551 is out. [GitHub](https://github.com/microsoft/PowerToys/releases/tag/v0.103.3551)
