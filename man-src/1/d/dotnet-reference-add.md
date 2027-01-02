---
title: "dotnet-reference-add(1)"
name: "dotnet-reference-add"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-reference-add/"
description: "dotnet-reference-add – Adds project-to-project (P2P) references."
---

<h2>dotnet reference add</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-reference-add - Adds project-to-project (P2P) references.</p> <p>If you’re using .NET 9 SDK or earlier, use the “verb first” form (dotnet-add-reference) instead. The “noun first” form was introduced in .NET 10. For more information, see More consistent command order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet reference add reference [-f|--framework &lt;FRAMEWORK&gt;]
     [--interactive] &lt;PROJECT_REFERENCES&gt; [--project &lt;PROJECT&gt;]
dotnet reference add -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet reference add command provides a convenient option to add project references to a project. After running the command, the &lt;ProjectReference&gt; elements are added to the project file.</p>
<dl> 
 
<dd> <pre>&lt;ItemGroup&gt;
  &lt;ProjectReference Include=&quot;app.csproj&quot; /&gt;
  &lt;ProjectReference Include=&quot;..\lib2\lib2.csproj&quot; /&gt;
  &lt;ProjectReference Include=&quot;..\lib1\lib1.csproj&quot; /&gt;
  &lt;ProjectReference Include=&quot;..\lib3\lib3.fsproj&quot; /&gt;
&lt;/ItemGroup&gt;
    </pre> </dd>
</dl> <h3>Add a reference to an assembly that isn’t in a project</h3>
<p>There’s no CLI command to add a reference to an assembly that isn’t in a project or a package. But you can do that by editing your <i>.csproj</i> file and adding markup similar to the following example:</p>
<dl> 
 
<dd> <pre>&lt;ItemGroup&gt;
  &lt;Reference Include=&quot;MyAssembly&quot;&gt;
    &lt;HintPath&gt;.\MyDLLFolder\MyAssembly.dll&lt;/HintPath&gt;
  &lt;/Reference&gt;
&lt;/ItemGroup&gt;
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PROJECT</b><b></b></dd>
</dl> <p>Specifies the project file. If not specified, the command searches the current directory for one.</p> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_REFERENCES</b><b></b></dd>
</dl> <p>Project-to-project (P2P) references to add. Specify one or more projects. Glob patterns (https://en.wikipedia.org/wiki/Glob_(programming)) are supported on Unix/Linux-based systems.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Adds project references only when targeting a specific framework using the TFM format.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Add a project reference:</dd>
<dd> <pre>dotnet reference add lib/lib.csproj --project app/app.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add a compatible .NET language (for example, F#) project reference, which works in both directions:</dd>
<dd> <pre>dotnet add app/app.csproj reference lib/lib.fsproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add multiple project references to the project in the current directory:</dd>
<dd> <pre>dotnet reference add lib1/lib1.csproj lib2/lib2.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add multiple project references using a globbing pattern on Linux/Unix:</dd>
<dd> <pre>dotnet reference add **/*.csproj --project app/app.csproj
    </pre> </dd></dl>
