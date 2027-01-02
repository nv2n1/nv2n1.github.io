---
title: "dotnet-workload-list(1)"
name: "dotnet-workload-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-list/"
description: "dotnet-workload-list – Lists installed workloads."
---

<h2>dotnet workload list</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-list - Lists installed workloads.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload list [-v|--verbosity &lt;LEVEL&gt;]
dotnet workload list [-?|-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload list command lists all installed workloads.</p>
<p>For more information about the dotnet workload commands, see the dotnet workload install command.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List the installed workloads:</dd>
<dd> <pre>dotnet workload list
    </pre> </dd></dl>
