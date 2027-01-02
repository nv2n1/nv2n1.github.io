---
title: "dotnet-workload-search(1)"
name: "dotnet-workload-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-search/"
description: "dotnet-workload-search – Searches for optional workloads."
---

<h2>dotnet workload search</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-search - Searches for optional workloads.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload search [&lt;SEARCH_STRING&gt;] [-v|--verbosity &lt;LEVEL&gt;] [version &lt;WORKLOAD_VERSION&gt;]
dotnet workload search -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload search command lists available workloads. You can filter the list by specifying all or part of the workload ID you’re looking for.</p>
<p>For more information about the dotnet workload commands, see the dotnet workload install command.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>SEARCH_STRING</b><b></b></dd>
</dl> <p>The workload ID to search for, or part of it. For example, if you specify maui, the command lists all of the workload IDs that have maui in their workload ID.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<p><b>version &lt;WORKLOAD_VERSION&gt;</b><b></b></p>
<p>A workload version to display, or one or more workloads and their versions joined by the @ character. Support for the @ character is available since 9.0.200 SDK.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List all available workloads:</dd>
<dd> <pre>dotnet workload search
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List all available workloads that have “maui” in their workload ID:</dd>
<dd> <pre>dotnet workload search maui
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search for a workload that matches the provided version:</dd>
<dd> <pre>dotnet workload search version maui@10.0.100
    </pre> </dd></dl>
