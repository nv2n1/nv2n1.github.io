---
title: "dotnet-msbuild(1)"
name: "dotnet-msbuild"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-msbuild/"
description: "dotnet-msbuild – Builds a project and all of its dependencies. Note: A solution or project file may need to be specified if there are multiple."
---

<h2>dotnet msbuild</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-msbuild - Builds a project and all of its dependencies. Note: A solution or project file may need to be specified if there are multiple.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet msbuild &lt;MSBUILD_ARGUMENTS&gt;
dotnet msbuild -h
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet msbuild command allows access to a fully functional MSBuild.</p>
<p>The command has the exact same capabilities as the existing MSBuild command-line client for SDK-style projects only. The options are all the same. For more information about the available options, see the MSBuild command-line reference.</p>
<p>The dotnet build command is equivalent to dotnet msbuild -restore.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Build a project and its dependencies:</dd>
<dd> <pre>dotnet msbuild
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Build a project and its dependencies using Release configuration:</dd>
<dd> <pre>dotnet msbuild -property:Configuration=Release
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the publish target and publish for the osx-x64 RID:</dd>
<dd> <pre>dotnet msbuild -target:Publish -property:RuntimeIdentifiers=osx-x64
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>See the whole project with all targets included by the SDK:</dd>
<dd> <pre>dotnet msbuild -preprocess
dotnet msbuild -preprocess:&lt;fileName&gt;.xml
    </pre> </dd></dl>
