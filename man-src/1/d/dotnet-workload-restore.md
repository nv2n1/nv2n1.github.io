---
title: "dotnet-workload-restore(1)"
name: "dotnet-workload-restore"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-restore/"
description: "dotnet-workload-restore – Installs workloads needed for a project or a solution."
---

<h2>dotnet workload restore</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-restore - Installs workloads needed for a project or a solution.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload restore [&lt;PROJECT | SOLUTION&gt;]
    [--configfile &lt;FILE&gt;] [--disable-parallel]
    [--ignore-failed-sources] [--include-previews] [--interactive]
    [--no-cache] [--skip-manifest-update] [-s|--source &lt;SOURCE&gt;] 
    [--temp-dir &lt;PATH&gt;] [-v|--verbosity &lt;LEVEL&gt;] [--version &lt;VERSION&gt;]
dotnet workload restore -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload restore command analyzes a project or solution to determine which workloads it needs, then installs any workloads that are missing.</p>
<p>For more information about the dotnet workload commands, see the dotnet workload install command.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PROJECT | SOLUTION</b><b></b></dd>
</dl> <p>The project or solution file to install workloads for. If a file is not specified, the command searches the current directory for one.</p> <h2>OPTIONS</h2>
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
<p><b>--skip-manifest-update</b><b></b></p>
<p>Skip updating the workload manifests. The workload manifests define what assets and versions need to be installed for each workload.</p>
<p><b>-s|--source &lt;SOURCE&gt;</b><b></b></p>
<p>Specifies the URI of the NuGet package source to use. This setting overrides all of the sources specified in the <i>nuget.config</i> files. Multiple sources can be provided by specifying this option multiple times.</p>
<p><b>--temp-dir &lt;PATH&gt;</b><b></b></p>
<p>Specify the temporary directory used to download and extract NuGet packages (must be secure).</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<p><b>--version</b><b></b></p>
<p>The workload set version to install or update to. If you specify the workload-set version in global.json, you can’t use the --version option to specify the workload-set version. To make it possible to use the --version option in that case, run the command outside of the path containing the global.json file. Available since 8.0.400 SDK. For more information, see .NET SDK workload sets.</p> <h3>Example</h3>
<dl> 
<dt>•</dt> 
<dd>Restore workloads needed by MyApp.csproj:</dd>
<dd> <pre>dotnet workload restore MyApp.csproj
    </pre> </dd></dl>
