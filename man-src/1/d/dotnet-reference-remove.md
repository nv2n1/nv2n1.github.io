---
title: "dotnet-reference-remove(1)"
name: "dotnet-reference-remove"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-reference-remove/"
description: "dotnet-reference-remove – Removes project-to-project (P2P) references."
---

<h2>dotnet reference remove</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-reference-remove - Removes project-to-project (P2P) references.</p> <p>If you’re using .NET 9 SDK or earlier, use the “verb first” form (dotnet-remove-reference) instead. The “noun first” form was introduced in .NET 10. For more information, see More consistent command order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet reference remove [-f|--framework &lt;FRAMEWORK&gt;] [--project &lt;PROJECT&gt;]
     &lt;PROJECT_REFERENCES&gt;
dotnet reference remove -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet reference remove command provides a convenient option to remove project references from a project.</p> <h2>ARGUMENTS</h2>
<p>PROJECT</p>
<p>Target project file. If not specified, the command searches the current directory for one.</p>
<p>PROJECT_REFERENCES</p>
<p>Project-to-project (P2P) references to remove. You can specify one or multiple projects. Glob patterns (https://en.wikipedia.org/wiki/Glob_(programming)) are supported on Unix/Linux based terminals.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Removes the reference only when targeting a specific framework using the TFM format.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Remove a project reference from the specified project:</dd>
<dd> <pre>dotnet reference remove lib/lib.csproj --project app/app.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove multiple project references from the project in the current directory:</dd>
<dd> <pre>dotnet reference remove lib1/lib1.csproj lib2/lib2.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove multiple project references using a glob pattern on Unix/Linux:</dd>
<dd> <pre>dotnet reference remove **/*.csproj` --project app/app.csproj
    </pre> </dd></dl>
