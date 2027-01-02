---
title: "dotnet-tool-update(1)"
name: "dotnet-tool-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-update/"
description: "dotnet-tool-update – Updates the specified .NET tool on your machine."
---

<h2>dotnet tool update</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-update - Updates the specified .NET tool on your machine.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool update &lt;PACKAGE_ID&gt; -g|--global
    [--add-source &lt;SOURCE&gt;] [--all] [--allow-downgrade]
    [--configfile &lt;FILE&gt;]
    [--disable-parallel] [--framework &lt;FRAMEWORK&gt;]
    [--ignore-failed-sources] [--interactive]
    [--no-cache] [--prerelease] [--source &lt;SOURCE&gt;]
    [-v|--verbosity &lt;LEVEL&gt;] [--version &lt;VERSION&gt;]
dotnet tool update &lt;PACKAGE_ID&gt; --tool-path &lt;PATH&gt;
    [--add-source &lt;SOURCE&gt;] [--all] [--allow-downgrade]
    [--configfile &lt;FILE&gt;]
    [--disable-parallel] [--framework &lt;FRAMEWORK&gt;]
    [--ignore-failed-sources] [--interactive] 
    [--no-cache] [--prerelease] [--source &lt;SOURCE&gt;]
    [-v|--verbosity &lt;LEVEL&gt;] [--version &lt;VERSION&gt;]
dotnet tool update &lt;PACKAGE_ID&gt; --local
    [--add-source &lt;SOURCE&gt;] [--all] [--allow-downgrade]
    [--configfile &lt;FILE&gt;]
    [--disable-parallel] [--framework &lt;FRAMEWORK&gt;]
    [--ignore-failed-sources] [--interactive]
    [--no-cache] [--prerelease] [--source &lt;SOURCE&gt;]
    [--tool-manifest &lt;PATH&gt;]
    [-v|--verbosity &lt;LEVEL&gt;] [--version &lt;VERSION&gt;]
dotnet tool update -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool update command provides a way for you to update .NET tools on your machine to the latest stable version of the package. The command uninstalls and reinstalls a tool, effectively updating it. To use the command, you specify one of the following options:</p>
<dl> 
<dt>•</dt> 
<dd>To update a global tool that was installed in the default location, use the --global option</dd> 
<dt>•</dt> 
<dd>To update a global tool that was installed in a custom location, use the --tool-path option.</dd> 
<dt>•</dt> 
<dd>To update a local tool, use the --local option.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_ID</b><b></b></dd>
</dl> <p>Name/ID of the NuGet package that contains the .NET global tool to update.</p>
<p>Starting in .NET 10.0.100 SDK, use the name/ID, and version separated by @ to update a .NET tool.</p>
<p>You can find the package name using the dotnet tool list command.</p> <h2>OPTIONS</h2>
<p><b>--add-source &lt;SOURCE&gt;</b><b></b></p>
<p>Adds an additional NuGet package source to use during installation. Feeds are accessed in parallel, not sequentially in some order of precedence. If the same package and version is in multiple feeds, the fastest feed wins. For more information, see What happens when a NuGet package is installed?.</p>
<dl> 
<dt>•</dt> 
<dd><b>--all</b><b></b></dd>
</dl> <p>Update all tools.</p> <p><b>--allow-downgrade</b><b></b></p>
<p>Allow package downgrade when installing or updating a .NET tool package. Suppresses the warning, “The requested version x.x.x is lower than existing version x.x.x.”</p>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>--disable-parallel</b><b></b></p>
<p>Prevents restoring multiple projects in parallel.</p>
<dl> 
<dt>•</dt> 
<dd><b>--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Specifies the target framework to update the tool for.</p> <dl> 
<dt>•</dt> 
<dd><b>-g|--global</b><b></b></dd>
</dl> <p>Specifies that the update is for a user-wide tool. Can’t be combined with the --tool-path option. Omitting both --global and --tool-path specifies that the tool to be updated is a local tool.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--ignore-failed-sources</b><b></b></dd>
</dl> <p>Treat package source failures as warnings.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--local</b><b></b></dd>
</dl> <p>Update the tool and the local tool manifest. Can’t be combined with the --global option or the --tool-path option.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-cache</b><b></b></dd>
</dl> <p>Do not cache packages and HTTP requests.</p> <dl> 
<dt>•</dt> 
<dd><b>--prerelease</b><b></b></dd>
</dl> <p>Include prerelease versions.</p> <p><b>--source &lt;SOURCE&gt;</b><b></b></p>
<p>Specifies the source for NuGet packages.</p>
<dl> 
<dt>•</dt> 
<dd><b>--tool-manifest &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path to the manifest file.</p> <dl> 
<dt>•</dt> 
<dd><b>--tool-path &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the location where the global tool is installed. PATH can be absolute or relative. Can’t be combined with the --global option. Omitting both --global and --tool-path specifies that the tool to be updated is a local tool.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>--version &lt;VERSION&gt;</b><b></b></dd>
</dl> <p>The version range of the tool package to update to. This cannot be used to downgrade versions, you must uninstall newer versions first.</p>
<p>Starting in .NET 8.0, --version Major.Minor.Patch refers to a specific major.minor.patch version, including unlisted versions. To get the latest version of a certain major.minor version instead, use --version Major.Minor.*.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd><b>dotnet tool update -g dotnetsay</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool update dotnetsay --tool-path c:\global-tools</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool located in a specific Windows directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool update dotnetsay --tool-path ~/bin</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool located in a specific Linux/macOS directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool update dotnetsay</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) local tool installed for the current directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool update -g dotnetsay --version 2.0.*</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool to the latest patch version, with a major version of 2, and a minor version of 0.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool update -g dotnetsay@2.1.7*</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool to the latest patch version, 2.1.7.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool update -g dotnetsay --version (2.0.0,2.1.7)</b><b></b></dd>
</dl> <p>Updates the dotnetsay (https://www.nuget.org/packages/dotnetsay/) global tool to the lowest version within the specified range (&gt; 2.0.0 &amp;&amp; &lt; 2.1.7), version 2.1.0 would be installed. For more information on semantic versioning ranges, see NuGet packaging version ranges.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Semantic versioning (https://semver.org)</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET global tool using the .NET CLI</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
