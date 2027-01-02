---
title: "dotnet-tool-uninstall(1)"
name: "dotnet-tool-uninstall"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-uninstall/"
description: "dotnet-tool-uninstall – Uninstalls the specified .NET tool from your machine."
---

<h2>dotnet tool uninstall</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-uninstall - Uninstalls the specified .NET tool from your machine.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool uninstall &lt;PACKAGE_NAME&gt; -g|--global
dotnet tool uninstall &lt;PACKAGE_NAME&gt; --tool-path &lt;PATH&gt; [--tool-manifest &lt;PATH&gt;]
dotnet tool uninstall &lt;PACKAGE_NAME&gt;
dotnet tool uninstall -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool uninstall command provides a way for you to uninstall .NET tools from your machine. To use the command, you specify one of the following options:</p>
<dl> 
<dt>•</dt> 
<dd>To uninstall a global tool that was installed in the default location, use the --global option.</dd> 
<dt>•</dt> 
<dd>To uninstall a global tool that was installed in a custom location, use the --tool-path option.</dd> 
<dt>•</dt> 
<dd>To uninstall a local tool, omit the --global and --tool-path options.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_NAME</b><b></b></dd>
</dl> <p>Name/ID of the NuGet package that contains the .NET tool to uninstall. You can find the package name using the dotnet tool list command.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-g|--global</b><b></b></dd>
</dl> <p>Specifies that the tool to be removed is from a user-wide installation. Can’t be combined with the --tool-path option. Omitting both --global and --tool-path specifies that the tool to be removed is a local tool.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--tool-path &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the location where to uninstall the tool. PATH can be absolute or relative. Can’t be combined with the --global option. Omitting both --global and --tool-path specifies that the tool to be removed is a local tool.</p> <dl> 
<dt>•</dt> 
<dd><b>--tool-manifest &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the manifest file that the tool is to be removed from. PATH can be absolute or relative. Can’t be combined with the --global option.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd><b>dotnet tool uninstall -g dotnetsay</b><b></b></dd>
</dl> <p>Uninstalls the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool uninstall dotnetsay --tool-path c:\global-tools</b><b></b></dd>
</dl> <p>Uninstalls the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool from a specific Windows directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool uninstall dotnetsay --tool-path ~/bin</b><b></b></dd>
</dl> <p>Uninstalls the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool from a specific Linux/macOS directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool uninstall dotnetsay</b><b></b></dd>
</dl> <p>Uninstalls the dotnetsay (https://www.nuget.org/packages/dotnetsay/) local tool from the current directory.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET global tool using the .NET CLI</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
