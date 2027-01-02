---
title: "dotnet-nuget-config-get(1)"
name: "dotnet-nuget-config-get"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-config-get/"
description: "dotnet-nuget-config-get – Gets the NuGet configuration settings that will be applied."
---

<h2>dotnet nuget config get</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.2xx SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-config-get - Gets the NuGet configuration settings that will be applied.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget config get &lt;ALL | CONFIG_KEY&gt; [--show-path] [--working-directory &lt;DIRECTORY&gt;]
dotnet nuget config get -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget config get Gets the NuGet configuration settings that will be applied from the config section.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>ALL</b><b></b></dd>
</dl> <p>Get all merged NuGet configuration settings from multiple NuGet configuration files that will be applied, when invoking NuGet command from the working directory path.</p> <dl> 
<dt>•</dt> 
<dd><b>CONFIG_KEY</b><b></b></dd>
</dl> <p>Get the effective value of the specified configuration settings of the config section.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--show-path</b><b></b></dd>
</dl> <p>Indicate that the NuGet configuration file path will be shown beside the configuration settings.</p> <dl> 
<dt>•</dt> 
<dd><b>--working-directory &lt;DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Specifies the directory to start from when listing configuration files. If not specified, the current directory is used.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Lists all the Nuget configuration settings being applied to the current directory:</dd>
<dd> <pre>dotnet nuget config get all
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Lists the repositoryPath value from the config section being applied to the specified directory:</dd>
<dd> <pre>dotnet nuget config get repositoryPath --working-directory &quot;C:/working-directory&quot;
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>nuGet.config reference</dd>
</dl>
