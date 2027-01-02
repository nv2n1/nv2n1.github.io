---
title: "dotnet-nuget-why(1)"
name: "dotnet-nuget-why"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-why/"
description: "dotnet-nuget-why – Shows the dependency graph for a particular package."
---

<h2>dotnet nuget why</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.4xx SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-why - Shows the dependency graph for a particular package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget why [&lt;PROJECT|SOLUTION&gt;] &lt;PACKAGE&gt; [-f|--framework &lt;FRAMEWORK&gt;]
dotnet nuget why -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget why command shows the dependency graph for a particular package for a given project or solution.</p>
<p>Starting with version 9.0.200, the command introduces support for runtime identifier (RID) specific packages by generating separate dependency trees for each RID and framework combination. For example, if a project targets net9.0 with the win-x64 RID, the command generates trees for net9.0/win-x64 and net9.0.</p> <h3>Older project format</h3>
<p>To use the command with projects that can’t be restored with the .NET SDK, you can pass a NuGet assets file in place of the project file (starting with the .NET 9 SDK):</p>
<dl> 
<dt>1.</dt> 
<dd>First, restore the project in Visual Studio or using msbuild.exe. By default, the assets file is in the project’s obj\ directory, but you can find the location with msbuild.exe path\to\project.proj -getProperty:ProjectAssetsFile.</dd> 
<dt>2.</dt> 
<dd>Run dotnet nuget why path\to\project.assets.json SomePackage.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PROJECT|SOLUTION</b><b></b></dd>
</dl> <p>The project or solution file to operate on. If a directory is specified, the command searches the directory for a project or solution file. If more than one project or solution is found, an error is thrown. If no value is provided, the current working directory is used by default.</p> <dl> 
<dt>•</dt> 
<dd><b>PACKAGE</b><b></b></dd>
</dl> <p>The package name to look up in the dependency graph.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>The target framework(s) for which dependency graphs are shown. You can pass multiple --framework options to see graphs for more than one framework.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Show the dependency graph for the package “System.Text.Json”:</dd>
<dd> <pre>dotnet nuget why System.Text.Json
    </pre> </dd></dl>
<p>[IMAGE: Example: Solution with multiple projects]</p> <dl> 
<dt>•</dt> 
<dd>Show the dependency graph for the package “System.Text.Json” for a specific project:</dd>
<dd> <pre>dotnet nuget why path/to/DotnetNuGetWhyPackage.csproj System.Text.Json
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Show the dependency graph for a specific target framework:</dd>
<dd> <pre>dotnet nuget why System.Text.Json --framework net6.0
    </pre> </dd></dl>
