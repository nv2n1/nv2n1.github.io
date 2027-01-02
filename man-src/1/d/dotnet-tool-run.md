---
title: "dotnet-tool-run(1)"
name: "dotnet-tool-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-run/"
description: "dotnet-tool-run – Invokes a local tool."
---

<h2>dotnet tool run</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-run - Invokes a local tool.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool run &lt;COMMAND NAME&gt; [--allow-roll-forward]
dotnet tool run -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool run command searches tool manifest files that are in scope for the current directory. When it finds a reference to the specified tool, it runs the tool. For more information, see Invoke a local tool.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>COMMAND_NAME</b><b></b></dd>
</dl> <p>The command name of the tool to run.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--allow-roll-forward</b><b></b></dd>
</dl> <p>Available starting with .NET 9.0 SDK. Allow tool to use a newer version of the .NET runtime if the runtime it targets isn’t installed.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h3>Example</h3>
<dl> 
<dt>•</dt> 
<dd><b>dotnet tool run dotnetsay</b><b></b></dd>
</dl> <p>Runs the dotnetsay local tool.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool run dotnetsay --allow-roll-forward</b><b></b></dd>
</dl> <p>Runs the dotnetsay local tool and allows it to run on newer .NET versions if the target runtime isn’t available.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
