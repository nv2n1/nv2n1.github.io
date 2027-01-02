---
title: "dotnet-tool-install(1)"
name: "dotnet-tool-install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-tool-install/"
description: "dotnet-tool-install – Installs the specified .NET tool on your machine."
---

<h2>dotnet tool install</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-tool-install - Installs the specified .NET tool on your machine.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet tool install &lt;PACKAGE_NAME&gt; -g|--global
    [--allow-downgrade] [--allow-roll-forward] [-a|--arch &lt;ARCHITECTURE&gt;]
    [--add-source &lt;SOURCE&gt;] [--configfile &lt;FILE&gt;] [--disable-parallel]
    [--framework &lt;FRAMEWORK&gt;] [--ignore-failed-sources] [--interactive]
    [--no-cache] [--prerelease] [--source &lt;SOURCE&gt;]
    [--tool-manifest &lt;PATH&gt;] [-v|--verbosity &lt;LEVEL&gt;]
    [--version &lt;VERSION_NUMBER&gt;]
dotnet tool install &lt;PACKAGE_NAME&gt; --tool-path &lt;PATH&gt;
    [--allow-downgrade] [--allow-roll-forward] [-a|--arch &lt;ARCHITECTURE&gt;]
    [--add-source &lt;SOURCE&gt;] [--configfile &lt;FILE&gt;] [--disable-parallel]
    [--framework &lt;FRAMEWORK&gt;] [--ignore-failed-sources] [--interactive]
    [--no-cache] [--prerelease] [--source &lt;SOURCE&gt;]
    [--tool-manifest &lt;PATH&gt;] [-v|--verbosity &lt;LEVEL&gt;]
    [--version &lt;VERSION_NUMBER&gt;]
dotnet tool install &lt;PACKAGE_NAME&gt; [--local]
    [--allow-downgrade] [--allow-roll-forward] [-a|--arch &lt;ARCHITECTURE&gt;]
    [--add-source &lt;SOURCE&gt;] [--configfile &lt;FILE&gt;]
    [--create-manifest-if-needed] [--disable-parallel]
    [--framework &lt;FRAMEWORK&gt;] [--ignore-failed-sources] [--interactive]
    [--no-cache] [--prerelease] [--source &lt;SOURCE&gt;]
    [--tool-manifest &lt;PATH&gt;] [-v|--verbosity &lt;LEVEL&gt;]
    [--version &lt;VERSION_NUMBER&gt;]
dotnet tool install -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet tool install command provides a way for you to install .NET tools on your machine. To use the command, you specify one of the following installation options:</p>
<dl> 
<dt>•</dt> 
<dd>To install a global tool in the default location, use the --global option.</dd> 
<dt>•</dt> 
<dd>To install a global tool in a custom location, use the --tool-path option.</dd> 
<dt>•</dt> 
<dd>To install a local tool, omit the --global and --tool-path options.</dd>
</dl> <p>[!WARNING] Make sure the directory you specify with the --tool-path option is secure. Tools installed in this location can be executed directly, so using an untrusted or shared path might introduce security risks.</p> <h3>Installation locations</h3> <h3>Global tools</h3>
<p>Global tools are installed in the following directories by default when you specify the -g or --global option:</p>

<table> <tr style="border-bottom-style: solid;"> <td>OS</td> <td>Path</td> </tr> <tr> <td>Linux/macOS</td> <td>$HOME/.dotnet/tools</td> </tr> <tr> <td>Windows</td> <td>%USERPROFILE%\.dotnet\tools</td> </tr>
</table>
<p>Executables are generated in these folders for each globally installed tool, although the actual tool binaries are nested deep into the sibling .store directory.</p> <p>On Linux after installing a command-line tool with dotnet tool, the tool can be executed only from the $HOME/.dotnet/tools path. To make the tool executable from any directory, update the PATH environment variable. To make the updated PATH environment variable permanent in your shell, update your shell settings. For Bash, this is the $HOME/.bashrc file.</p> <h3>--tool-path tools</h3>
<p>Tools with explicit tool paths are stored wherever you specified the --tool-path parameter to point to. They’re stored in the same way as global tools: an executable binary with the actual binaries in a sibling .store directory.</p> <h3>Local tools</h3>
<p>Local tools are stored in the NuGet global directory, whatever you’ve set that to be. There are shim files in $HOME/.dotnet/toolResolverCache for each local tool that point to where the tools are within that location.</p>
<p>References to local tools are added to a <i>dotnet-tools.json</i> file in a <i>.config</i> directory under the current directory. Starting in .NET 10, if a manifest file doesn’t exist yet, one is created automatically. You can also create one manually by running the following command:</p>
<dl> 
 
<dd> <pre>dotnet new tool-manifest
    </pre> </dd>
</dl>
<p>For more information, see Install a local tool.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_NAME</b><b></b></dd>
</dl> <p>Name/ID of the NuGet package that contains the .NET tool to install.</p>
<p>Starting in .NET 10.0.100 SDK, use the name/ID, and version separated by @ to install a .NET tool.</p> <h2>OPTIONS</h2>
<p><b>--allow-downgrade</b><b></b></p>
<p>Allow package downgrade when installing or updating a .NET tool package. Suppresses the warning, “The requested version x.x.x is lower than existing version x.x.x.”</p>
<dl> 
<dt>•</dt> 
<dd><b>--allow-roll-forward</b><b></b></dd>
</dl> <p>Available starting with .NET 9.0 SDK. Allow tool to use a newer version of the .NET runtime if the runtime it targets isn’t installed.</p> <p><b>-a|--arch &lt;ARCHITECTURE&gt;</b><b></b></p>
<p>Specifies the target architecture. This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --arch x86 sets the RID to win-x86. If you use this option, don’t use the -r|--runtime option. Available since .NET 6 Preview 7.</p>
<p><b>--add-source &lt;SOURCE&gt;</b><b></b></p>
<p>Adds an additional NuGet package source to use during installation. Feeds are accessed in parallel, not sequentially in some order of precedence. If the same package and version is in multiple feeds, the fastest feed wins. For more information, see What happens when a NuGet package is installed?.</p>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<dl> 
<dt>•</dt> 
<dd><b>--create-manifest-if-needed</b><b></b></dd>
</dl> <p>Available starting in .NET 8 SDK.</p>
<p>Applies to local tools. To find a manifest, the search algorithm searches up the directory tree for dotnet-tools.json or a .config folder that contains a dotnet-tools.json file.</p>
<p>If a tool-manifest can’t be found and the --create-manifest-if-needed option is set to false, the CannotFindAManifestFile error occurs.</p>
<p>If a tool-manifest can’t be found and the --create-manifest-if-needed option is set to true (or, in .NET 10 and later versions, when not specified), the tool creates a manifest automatically. It chooses a folder for the manifest as follows:</p>
<dl> 
<dt>•</dt> 
<dd>Walk up the directory tree searching for a directory that has a .git subfolder. If one is found, create the manifest in that directory.</dd> 
<dt>•</dt> 
<dd>If the previous step doesn’t find a directory, walk up the directory tree searching for a directory that has a .sln or .git file. If one is found, create the manifest in that directory.</dd> 
<dt>•</dt> 
<dd>If neither of the previous two steps finds a directory, create the manifest in the current working directory.</dd>
</dl>
<p>For more information on how manifests are located, see Install a local tool.</p>
<p>Starting in .NET 10, a manifest is created automatically if no tools manifest is found. This change can be a breaking change. You can opt out by passing --create-manifest-if-needed=false.</p> <p>[!WARNING] Don’t run tool commands from the <b>Downloads</b> folder or any shared location. The CLI walks up the directory tree to find a tool manifest, which might cause it to use a manifest you don’t expect. Always run tool commands from a trusted, project-specific directory.</p> <p><b>--disable-parallel</b><b></b></p>
<p>Prevents restoring multiple projects in parallel.</p>
<dl> 
<dt>•</dt> 
<dd><b>--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Specifies the target framework to install the tool for. By default, the .NET SDK tries to choose the most appropriate target framework.</p> <dl> 
<dt>•</dt> 
<dd><b>-g|--global</b><b></b></dd>
</dl> <p>Specifies that the installation is user wide. Can’t be combined with the --tool-path option. Omitting both --global and --tool-path specifies a local tool installation.</p> <p><b>--source &lt;SOURCE&gt;</b><b></b></p>
<p>Specifies the source for NuGet packages.</p>
<p><b>-?|-h|--help</b><b></b></p>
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
<dd><b>--no-cache</b><b> or --no-http-cache</b><b></b></dd>
</dl> <p>Don’t cache packages and HTTP requests.</p> <dl> 
<dt>•</dt> 
<dd><b>--prerelease</b><b></b></dd>
</dl> <p>Include prerelease packages.</p> <dl> 
<dt>•</dt> 
<dd><b>--tool-manifest &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path to the manifest file.</p> <dl> 
<dt>•</dt> 
<dd><b>--tool-path &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the location to install the Global Tool. PATH can be absolute or relative. If PATH doesn’t exist, the command tries to create it. Omitting both --global and --tool-path specifies a local tool installation.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>--version &lt;VERSION_NUMBER&gt;</b><b></b></dd>
</dl> <p>The version of the tool to install. By default, the latest stable package version is installed. Use this option to install preview or older versions of the tool.</p>
<p>Starting with .NET 8, --version Major.Minor.Patch refers to a specific major/minor/patch version, including unlisted versions. To get the latest version of a certain major/minor version instead, use --version Major.Minor.*.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd><b>dotnet tool install -g dotnetsay</b><b></b></dd>
</dl> <p>Installs dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool in the default location.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install dotnetsay --tool-path c:\global-tools</b><b></b></dd>
</dl> <p>Installs dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool in a specific Windows directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install dotnetsay --tool-path ~/bin</b><b></b></dd>
</dl> <p>Installs dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool in a specific Linux/macOS directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install -g dotnetsay --version 2.0.0</b><b></b></dd>
</dl> <p>Installs version 2.0.0 of dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install -g dotnetsay@2.1.7</b><b></b></dd>
</dl> <p>Installs version 2.1.7 of dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install dotnetsay</b><b></b></dd>
</dl> <p>Installs dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a local tool for the current directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install dotnetsay@2.1.7</b><b></b></dd>
</dl> <p>Installs version 2.1.7 of dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a local tool for the current directory.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install -g dotnetsay --verbosity minimal</b><b></b></dd>
</dl> <p>Installs dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool with the verbosity of minimal. The default verbosity for global tool is quiet.</p> <dl> 
<dt>•</dt> 
<dd><b>dotnet tool install -g dotnetsay --allow-roll-forward</b><b></b></dd>
</dl> <p>Installs dotnetsay (https://www.nuget.org/packages/dotnetsay/) as a global tool and allows it to run on newer .NET versions if the target runtime isn’t available.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET tools</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET global tool using the .NET CLI</dd> 
<dt>•</dt> 
<dd>Tutorial: Install and use a .NET local tool using the .NET CLI</dd>
</dl>
