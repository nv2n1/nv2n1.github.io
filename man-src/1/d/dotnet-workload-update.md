---
title: "dotnet-workload-update(1)"
name: "dotnet-workload-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-update/"
description: "dotnet-workload-update – Updates installed workloads."
---

<h2>dotnet workload update</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-update - Updates installed workloads.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload update
    [--advertising-manifests-only]
    [--configfile &lt;FILE&gt;] [--disable-parallel]
    [--from-previous-sdk] [--ignore-failed-sources]
    [--include-previews] [--interactive] [--no-cache]
    [-s|--source &lt;SOURCE&gt;] [--temp-dir &lt;PATH&gt;]
    [-v|--verbosity &lt;LEVEL&gt;] [--version]
dotnet workload update -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload update command updates all installed workloads to the newest available versions. It queries Nuget.org for updated workload manifests. It then updates local manifests, downloads new versions of the installed workloads, and removes all old versions of each workload.</p>
<p>When the command is in workload-set update mode, workloads are updated according to the workload-set version, not the latest version of each individual workload. For more information, see .NET SDK workload sets. workload-set mode is available since 8.0.400 SDK.</p>
<p>For more information about the dotnet workload commands, see the dotnet workload install command.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--advertising-manifests-only</b><b></b></dd>
</dl> <p>Downloads advertising manifests but doesn’t update any workloads.</p> <p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>--disable-parallel</b><b></b></p>
<p>Prevents restoring multiple projects in parallel.</p>
<dl> 
<dt>•</dt> 
<dd><b>--from-previous-sdk</b><b></b></dd>
</dl> <p>Include workloads installed with previous SDK versions in the update.</p> <p><b>-?|-h|--help</b><b></b></p>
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
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. If you specify detailed or diagnostic verbosity, the command displays information about the Nuget packages that it downloads.</p>
<p><b>--version</b><b></b></p>
<p>The workload set version to install or update to. If you specify the workload-set version in global.json, you can’t use the --version option to specify the workload-set version. To make it possible to use the --version option in that case, run the command outside of the path containing the global.json file. Available since 8.0.400 SDK. For more information, see .NET SDK workload sets.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Update the installed workloads to the latest version of each individual workload:</dd>
<dd> <pre>dotnet workload config --update-mode manifests
dotnet workload update
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Update the installed workloads to the latest workload set version:</dd>
<dd> <pre>dotnet workload config --update-mode workload-set
dotnet workload update
    </pre> </dd></dl>
