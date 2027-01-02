---
title: "dotnet-workload-uninstall(1)"
name: "dotnet-workload-uninstall"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-uninstall/"
description: "dotnet-workload-uninstall – Uninstalls a specified workload."
---

<h2>dotnet workload uninstall</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-uninstall - Uninstalls a specified workload.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload uninstall &lt;WORKLOAD_ID...&gt;
dotnet workload uninstall -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload uninstall command uninstalls one or more workloads.</p>
<p>For more information about the dotnet workload commands, see the dotnet workload install command.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>WORKLOAD_ID...</b><b></b></dd>
</dl> <p>The workload ID or multiple IDs to uninstall.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Uninstall the maui workload:</dd>
<dd> <pre>dotnet workload uninstall maui
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Uninstall the maui-android and maui-ios workloads:</dd>
<dd> <pre>dotnet workload uninstall maui-android maui-ios
    </pre> </dd></dl>
