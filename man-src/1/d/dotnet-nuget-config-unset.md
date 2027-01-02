---
title: "dotnet-nuget-config-unset(1)"
name: "dotnet-nuget-config-unset"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-config-unset/"
description: "dotnet-nuget-config-unset – Removes the key-value pair from a specified NuGet configuration setting."
---

<h2>dotnet nuget config unset</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.2xx SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-config-unset - Removes the key-value pair from a specified NuGet configuration setting.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget config unset &lt;CONFIG-KEY&gt; [--configfile &lt;FILE&gt;]
dotnet nuget config unset -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget config unset unsets the values for NuGet configuration settings that will be applied from the config section.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>CONFIG_KEY</b><b></b></dd>
</dl> <p>The key of the settings that are to be removed.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Removes’s the repositoryPath config value from the specified configuration file:</dd>
<dd> <pre>dotnet nuget config unset repositoryPath --configfile &quot;C:/nuget.config&quot;
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>nuGet.config reference</dd>
</dl>
