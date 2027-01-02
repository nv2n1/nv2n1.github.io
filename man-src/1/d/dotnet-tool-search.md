---
title: "dotnet-tool-search(1)"
name: "dotnet-tool-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-search/"
description: "dotnet-tool-search – Searches all .NET tools that are published to NuGet."
---

<h2>dotnet tool search</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-search - Searches all .NET tools that are published to NuGet.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool search [--detail]  [--prerelease]
    [--skip &lt;NUMBER&gt;] [--take &lt;NUMBER&gt;] &lt;SEARCH TERM&gt;
dotnet tool search -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool search command provides a way for you to search NuGet for tools that can be used as .NET global, tool-path, or local tools. The command searches the tool names and metadata such as titles, descriptions, and tags.</p>
<p>The command uses the NuGet Search API. It filters on packageType=dotnettool to select only .NET tool packages.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--detail</b><b></b></dd>
</dl> <p>Shows detailed results from the query.</p> <dl> 
<dt>•</dt> 
<dd><b>--prerelease</b><b></b></dd>
</dl> <p>Includes pre-release packages.</p> <dl> 
<dt>•</dt> 
<dd><b>--skip &lt;NUMBER&gt;</b><b></b></dd>
</dl> <p>Specifies the number of query results to skip. Used for pagination.</p> <dl> 
<dt>•</dt> 
<dd><b>--take &lt;NUMBER&gt;</b><b></b></dd>
</dl> <p>Specifies the number of query results to show. Used for pagination.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Search NuGet.org for .NET tools that have “format” in their package name or description:</dd>
<dd> <pre>dotnet tool search format
    </pre> </dd></dl>
<p>The output looks like the following example:</p>
<dl> 
 
<dd> <pre>Package ID                              Latest Version      Authors                                                                     Downloads      Verified
---------------------------------------------------------------------------------------------------------------------------------------------------------------
dotnet-format                           4.1.131201          Microsoft                                                                   496746
bsoa.generator                          1.0.0               Microsoft                                                                   533
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Search NuGet.org for .NET tools that have “format” in their package name or metadata, show only the first result, and show a detailed view.</dd>
<dd> <pre>dotnet tool search format --take 1 --detail
    </pre> </dd></dl>
<p>The output looks like the following example:</p>
<dl> 
 
<dd> <pre>----------------
dotnet-format
Latest Version: 4.1.131201
Authors: Microsoft
Tags:
Downloads: 496746
Verified: False
Description: Command line tool for formatting C# and Visual Basic code files based on .editorconfig settings.
Versions:
        3.0.2 Downloads: 1973
        3.0.4 Downloads: 9064
        3.1.37601 Downloads: 114730
        3.2.107702 Downloads: 13423
        3.3.111304 Downloads: 131195
        4.0.130203 Downloads: 78610
        4.1.131201 Downloads: 145927
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET global tool using the .NET CLI</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
