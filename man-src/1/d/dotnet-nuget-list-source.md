---
title: "dotnet-nuget-list-source(1)"
name: "dotnet-nuget-list-source"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-list-source/"
description: "dotnet-nuget-list-source – Lists all configured NuGet sources."
---

<h2>dotnet nuget list source</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-list-source - Lists all configured NuGet sources.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget list source [--format [Detailed|Short]] [--configfile &lt;FILE&gt;]
dotnet nuget list source -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget list source command lists all existing sources from your NuGet configuration files.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<dl> 
<dt>•</dt> 
<dd><b>--format [Detailed|Short]</b><b></b></dd>
</dl> <p>The format of the list command output: Detailed (the default) and Short.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List configured sources from the current directory:</dd>
<dd> <pre>dotnet nuget list source
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Package source sections in NuGet.config files</dd> 
<dt>•</dt> 
<dd>sources command (nuget.exe)</dd>
</dl>
