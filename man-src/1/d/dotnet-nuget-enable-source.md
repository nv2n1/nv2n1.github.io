---
title: "dotnet-nuget-enable-source(1)"
name: "dotnet-nuget-enable-source"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-enable-source/"
description: "dotnet-nuget-enable-source – Enable a NuGet source."
---

<h2>dotnet nuget enable source</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-enable-source - Enable a NuGet source.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget enable source &lt;NAME&gt; [--configfile &lt;FILE&gt;]
dotnet nuget enable source -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget enable source command enables an existing source in your NuGet configuration files.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>Name of the source.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Enable a source with name of mySource:</dd>
<dd> <pre>dotnet nuget enable source mySource
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Package source sections in NuGet.config files</dd> 
<dt>•</dt> 
<dd>sources command (nuget.exe)</dd>
</dl>
