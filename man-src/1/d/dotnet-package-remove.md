---
title: "dotnet-package-remove(1)"
name: "dotnet-package-remove"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-package-remove/"
description: "dotnet-package-remove – Removes a package reference from a project file."
---

<h2>dotnet package remove</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-package-remove - Removes a package reference from a project file.</p> <p>If you’re using .NET 9 SDK or earlier, use the “verb first” form (dotnet-remove-package) instead. The “noun first” form was introduced in .NET 10. For more information, see More consistent command order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet package remove &lt;PACKAGE_NAME&gt;  
  [--file &lt;FILE&gt;] [--interactive] [--project &lt;PROJECT&gt;]
dotnet package remove -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet package remove command provides a convenient option to remove a NuGet package reference from a project.</p> <h2>ARGUMENTS</h2>
<p>PACKAGE_NAME</p>
<p>The package reference to remove.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--file &lt;FILE&gt;</b><b></b></dd>
</dl> <p>The file-based app to operate on.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>-p|--project &lt;PROJECT&gt;</b><b></b></dd>
</dl> <p>The project file to operate on. If a solution file is specified, the command will update the package in all projects in the solution that reference it. If not specified, the command will search the current directory for a project file.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Remove Newtonsoft.Json NuGet package from a project in the current directory:</dd>
<dd> <pre>dotnet package remove Newtonsoft.Json
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove Newtonsoft.Json NuGet package from a specific project file:</dd>
<dd> <pre>dotnet package remove Newtonsoft.Json --file MyApp.cs
    </pre> </dd></dl>
