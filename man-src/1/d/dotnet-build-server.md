---
title: "dotnet-build-server(1)"
name: "dotnet-build-server"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-build-server/"
description: "dotnet-build-server – Interacts with servers started by a build."
---

<h2>dotnet build-server</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-build-server - Interacts with servers started by a build.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet build-server shutdown [--msbuild] [--razor] [--vbcscompiler]
dotnet build-server shutdown -h|--help
dotnet build-server -h|--help
    </pre> </dd>
</dl><h3>Commands</h3><dl> 
<dt>•</dt> 
<dd><b>shutdown</b><b></b></dd>
</dl><p>Shuts down build servers that are started from dotnet. By default, all servers are shut down.</p><h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--msbuild</b><b></b></dd>
</dl> <p>Shuts down the MSBuild build server.</p> <dl> 
<dt>•</dt> 
<dd><b>--razor</b><b></b></dd>
</dl> <p>Shuts down the Razor build server.</p> <dl> 
<dt>•</dt> 
<dd><b>--vbcscompiler</b><b></b></dd>
</dl> <p>Shuts down the VB/C# compiler build server.</p>
