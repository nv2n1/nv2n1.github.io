---
title: "dotnet-workload(1)"
name: "dotnet-workload"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload/"
description: "dotnet-workload – Provides information about the available workload commands and installed workloads."
---

<h2>dotnet workload command</h2>
<p><b>This article applies to:</b> ✔️ .NET 7 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload - Provides information about the available workload commands and installed workloads.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload [--info]
dotnet workload -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload command provides commands for working with .NET workloads. For example, dotnet workload install installs a particular workload. Each command defines its own options and arguments. All commands support the --help option for printing out brief documentation about how to use the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--version</b><b></b></dd>
</dl> <p>Displays the current workload set version.</p> <dl> 
<dt>•</dt> 
<dd><b>--info</b><b></b></dd>
</dl> <p>Prints out detailed information about installed workloads, including their installation source, manifest version, manifest path, and install type.</p> <dl> 
<dt>•</dt> 
<dd><b>-?|-h|--help</b><b></b></dd>
</dl> <p>Prints out a list of available commands.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Install a workload</dd> 
<dt>•</dt> 
<dd>List the installed workloads on your machine</dd> 
<dt>•</dt> 
<dd>Show workloads available to install</dd>
</dl>
