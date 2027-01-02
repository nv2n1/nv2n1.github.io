---
title: "dotnet-nuget-config-set(1)"
name: "dotnet-nuget-config-set"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-config-set/"
description: "dotnet-nuget-config-set – Set the value of a specified NuGet configuration setting."
---

<h2>dotnet nuget config set</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.2xx SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-config-set - Set the value of a specified NuGet configuration setting.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget config set &lt;CONFIG-KEY&gt; &lt;CONFIG-VALUE&gt; [--configfile &lt;FILE&gt;]
dotnet nuget config set -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget config set sets the values for NuGet configuration settings that will be applied from the config section.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>CONFIG_KEY</b><b></b></dd>
</dl> <p>The key of the settings that are to be set.</p> <dl> 
<dt>•</dt> 
<dd><b>CONFIG-VALUE</b><b></b></dd>
</dl> <p>The value of the settings that are to be set.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Sets the repositoryPath configuration value c:\installed_packages to the current directory:</dd>
<dd> <pre>dotnet nuget config set repositoryPath &quot;c:\installed_packages&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Sets the repositoryPath configuration value c:\installed_packages to the specified configuration file:</dd>
<dd> <pre>dotnet nuget config set repositoryPath &quot;c:\installed_packages&quot; --configfile &quot;c:\nuget.config&quot;
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>nuGet.config reference</dd>
</dl>
