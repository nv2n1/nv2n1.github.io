---
title: "dotnet-new-details(1)"
name: "dotnet-new-details"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new-details/"
description: "dotnet-new-details – Displays template package metadata."
---

<h2>dotnet new details</h2>
<p><b>This article applies to:</b> ✔️ .NET 8</p> <h2>NAME</h2>
<p>dotnet-new-details - Displays template package metadata.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new details [&lt;PACKAGE_NAME&gt;] [--interactive] [--add-source|--nuget-source &lt;SOURCE&gt;]
    [--force] [-d|--diagnostics] [-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new details command displays the metadata of the template package from the package name provided. By default, the command searches for the latest available version. If the package is installed locally or is found on the official NuGet website, it also displays the templates that the package contains, otherwise it only displays basic metadata.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_NAME</b><b></b></dd>
</dl> <p>The package identifier to display the details for.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--add-source|--nuget-source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>By default, dotnet new details uses the hierarchy of NuGet configuration files from the current directory to determine the NuGet sources for the operation. Specify --nuget-source to use a source in addition to the configured sources. To check the configured sources for the current directory, use dotnet nuget list source. For more information, see Common NuGet Configurations.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Display package data from the latest version of NUnit templates:</dd>
<dd> <pre>dotnet new details NUnit3.DotNetNew.Template
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Display package data of the NUnit templates from a custom NuGet source using interactive mode:</dd>
<dd> <pre>dotnet new details NUnit3.DotNetNew.Template --add-source &quot;https://api.my-custom-nuget.com/v3/index.json&quot; --interactive
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new command</dd> 
<dt>•</dt> 
<dd>dotnet new uninstall command</dd> 
<dt>•</dt> 
<dd>dotnet new list command</dd> 
<dt>•</dt> 
<dd>dotnet new search command</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd>
</dl>
