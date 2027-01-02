---
title: "dotnet-reference-list(1)"
name: "dotnet-reference-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-reference-list/"
description: "dotnet-reference-list – Lists project-to-project references."
---

<h2>dotnet reference list</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-reference-list - Lists project-to-project references.</p> <p>If you’re using .NET 9 SDK or earlier, use the “verb first” form (dotnet-list-reference) instead. The “noun first” form was introduced in .NET 10. For more information, see More consistent command order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet reference list [--project &lt;PROJECT&gt;]
dotnet reference list -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet reference list command provides a convenient option to list project references for a given project.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PROJECT</b><b></b></dd>
</dl> <p>The project file to operate on. If a file is not specified, the command will search the current directory for one.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List the project references for the specified project:</dd>
<dd> <pre>dotnet reference list --project app/app.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List the project references for the project in the current directory:</dd>
<dd> <pre>dotnet reference list
    </pre> </dd></dl>
