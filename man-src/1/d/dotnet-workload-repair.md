---
title: "dotnet-workload-repair(1)"
name: "dotnet-workload-repair"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-repair/"
description: "dotnet-workload-repair – Repairs workloads installations."
---

<h2>dotnet workload repair</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-repair - Repairs workloads installations.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload repair
    [--configfile] [--disable-parallel] [--ignore-failed-sources]
    [--interactive] [--no-cache]
    [-s|--source &lt;SOURCE&gt;] [--temp-dir &lt;PATH&gt;]
    [-v|--verbosity &lt;LEVEL&gt;]
dotnet workload repair -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload repair command reinstalls all installed workloads. Workloads are made up of multiple workload packs and it’s possible to get into a state where some installed successfully but others didn’t. For example, a dotnet workload install command might not finish installing because of a dropped internet connection.</p>
<p>For more information about the dotnet workload commands, see the dotnet workload install command.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>--disable-parallel</b><b></b></p>
<p>Prevents restoring multiple projects in parallel.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--ignore-failed-sources</b><b></b></p>
<p>Treats package source failures as warnings.</p>
<p><b>--include-previews</b><b></b></p>
<p>Allows prerelease workload manifests.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<p><b>--no-cache</b><b></b></p>
<p>Prevents caching of packages and http requests.</p>
<p><b>-s|--source &lt;SOURCE&gt;</b><b></b></p>
<p>Specifies the URI of the NuGet package source to use. This setting overrides all of the sources specified in the <i>nuget.config</i> files. Multiple sources can be provided by specifying this option multiple times.</p>
<p><b>--temp-dir &lt;PATH&gt;</b><b></b></p>
<p>Specify the temporary directory used to download and extract NuGet packages (must be secure).</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Repair all installed workloads:</dd>
<dd> <pre>dotnet workload repair
    </pre> </dd></dl>
