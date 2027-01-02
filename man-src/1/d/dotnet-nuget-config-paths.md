---
title: "dotnet-nuget-config-paths(1)"
name: "dotnet-nuget-config-paths"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-config-paths/"
description: "dotnet-nuget-config-paths – Lists nuget configuration files currently being applied to a directory."
---

<h2>dotnet nuget config paths</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.2xx SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-config-paths - Lists nuget configuration files currently being applied to a directory.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget config paths [--working-directory &lt;DIRECTORY&gt;]
dotnet nuget config paths -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget config paths Lists the paths to all NuGet configuration files that will be applied when invoking NuGet commands in a specific directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--working-directory &lt;DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Specifies the directory to start from when listing configuration files. If not specified, the current directory is used.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Lists Nuget configuration files being applied to the current directory:</dd>
<dd> <pre>dotnet nuget config paths
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Lists Nuget configuration files being applied to the specified directory:</dd>
<dd> <pre>dotnet nuget config paths --working-directory &quot;C:/working-directory&quot;
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>nuGet.config reference</dd>
</dl>
