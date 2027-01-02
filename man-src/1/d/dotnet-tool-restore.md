---
title: "dotnet-tool-restore(1)"
name: "dotnet-tool-restore"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-restore/"
description: "dotnet-tool-restore – Installs the .NET local tools that are in scope for the current directory."
---

<h2>dotnet tool restore</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-restore - Installs the .NET local tools that are in scope for the current directory.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool restore
    [--configfile &lt;FILE&gt;] [--add-source &lt;SOURCE&gt;]
    [--tool-manifest &lt;PATH_TO_MANIFEST_FILE&gt;] [--disable-parallel]
    [--ignore-failed-sources] [--no-cache] [--interactive]
    [-v|--verbosity &lt;LEVEL&gt;]
dotnet tool restore -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool restore command finds the tool manifest file that is in scope for the current directory and installs the tools that are listed in it. For information about manifest files, see Install a local tool and Invoke a local tool.</p>
<p>For information about where local tools are stored, see dotnet tool install.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>--add-source &lt;SOURCE&gt;</b><b></b></p>
<p>Adds an additional NuGet package source to use during installation. Feeds are accessed in parallel, not sequentially in some order of precedence. If the same package and version is in multiple feeds, the fastest feed wins. For more information, see What happens when a NuGet package is installed?.</p>
<dl> 
<dt>•</dt> 
<dd><b>--tool-manifest &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path to the manifest file.</p> <p><b>--disable-parallel</b><b></b></p>
<p>Prevents restoring multiple projects in parallel.</p>
<dl> 
<dt>•</dt> 
<dd><b>--ignore-failed-sources</b><b></b></dd>
</dl> <p>Treat package source failures as warnings.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-cache</b><b></b></dd>
</dl> <p>Do not cache packages and http requests.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>Example</h3>
<dl> 
<dt>•</dt> 
<dd><b>dotnet tool restore</b><b></b></dd>
</dl> <p>Restores local tools for the current directory.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
