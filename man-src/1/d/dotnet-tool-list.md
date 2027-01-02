---
title: "dotnet-tool-list(1)"
name: "dotnet-tool-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-list/"
description: "dotnet-tool-list – Lists all .NET tools of the specified type currently installed on your machine."
---

<h2>dotnet tool list</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-list - Lists all .NET tools of the specified type currently installed on your machine.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool list -g|--global
dotnet tool list --tool-path &lt;PATH&gt;
dotnet tool list --local
dotnet tool list [&lt;PACKAGE_ID&gt;]
dotnet tool list
dotnet tool list -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool list command provides a way for you to list .NET global, tool-path, or local tools installed on your machine. The command lists the package name, version installed, and the tool command. To use the command, you specify one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>To list global tools installed in the default location, use the --global option</dd> 
<dt>•</dt> 
<dd>To list global tools installed in a custom location, use the --tool-path option.</dd> 
<dt>•</dt> 
<dd>To list local tools, use the --local option or omit the --global, --tool-path, and --local options.</dd> 
<dt>•</dt> 
<dd>To list a specific tool, use the optional PACKAGE_ID argument.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_ID</b><b></b></dd>
</dl> <p>Lists the tool that has the supplied package ID if the tool is installed. Can be used in conjunction with options. Provides a way to check if a specific tool was installed. If no tool with the specified package ID is found, the command lists headings with no detail rows. The command always returns 0.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-g|--global</b><b></b></dd>
</dl> <p>Lists user-wide global tools. Can’t be combined with the --tool-path option. Omitting both --global and --tool-path lists local tools.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--local</b><b></b></dd>
</dl> <p>Lists local tools for the current directory. Can’t be combined with the --global or --tool-path options. Omitting both --global and --tool-path lists local tools even if --local is not specified.</p> <dl> 
<dt>•</dt> 
<dd><b>--tool-path &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies a custom location where to find global tools. PATH can be absolute or relative. Can’t be combined with the --global option. Omitting both --global and --tool-path lists local tools.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd><b>dotnet tool list -g</b><b></b></dd>
</dl> <p>Lists all global tools installed user-wide on your machine (current user profile).</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool list --tool-path c:\global-tools</b><b></b></dd>
</dl> <p>Lists the global tools from a specific Windows directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool list --tool-path ~/bin</b><b></b></dd>
</dl> <p>Lists the global tools from a specific Linux/macOS directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool list</b><b></b> or <b>dotnet tool list --local</b><b></b></dd>
</dl> <p>Lists all local tools available in the current directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool list -g dotnetsay</b><b></b></dd>
</dl> <p>Lists the global tool with the package ID dotnetsay (https://www.nuget.org/packages/dotnetsay/)</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool list dotnetsay</b><b></b></dd>
</dl> <p>Lists the local tool with the package ID dotnetsay (https://www.nuget.org/packages/dotnetsay/)</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET global tool using the .NET CLI</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
