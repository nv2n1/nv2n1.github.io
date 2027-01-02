---
title: "dotnet(1)"
name: "dotnet"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet/"
description: "dotnet – The generic driver for the .NET CLI."
---

<h2>dotnet command</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet - The generic driver for the .NET CLI.</p> <h2>SYNOPSIS</h2>
<p>To get information about the available commands and the environment:</p><dl> 
 
<dd> <pre>dotnet [--version] [--info] [--list-runtimes] [--list-sdks]
dotnet -h|--help
    </pre> </dd>
</dl><p>To run a command (requires SDK installation):</p><dl> 
 
<dd> <pre>dotnet &lt;COMMAND&gt; [-d|--diagnostics] [-h|--help] [--verbosity &lt;LEVEL&gt;]
    [command-options] [arguments]
    </pre> </dd>
</dl><p>To run an application:</p><dl> 
 
<dd> <pre>dotnet [--additionalprobingpath &lt;PATH&gt;] [--additional-deps &lt;PATH&gt;]
    [--fx-version &lt;VERSION&gt;]  [--roll-forward &lt;SETTING&gt;]
    &lt;PATH_TO_APPLICATION&gt; [arguments]
dotnet exec [--additionalprobingpath &lt;PATH&gt;] [--additional-deps &lt;PATH&gt;]
    [--depsfile &lt;PATH&gt;]
    [--fx-version &lt;VERSION&gt;]  [--roll-forward &lt;SETTING&gt;]
    [--runtimeconfig &lt;PATH&gt;]
    &lt;PATH_TO_APPLICATION&gt; [arguments]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet command has two functions:</p>
<dl> 
<dt>•</dt> 
<dd>It provides commands for working with .NET projects.</dd>
</dl> <p>For example, dotnet build builds a project. Each command defines its own options and arguments. All commands support the --help option for printing out brief documentation about how to use the command.</p> <dl> 
<dt>•</dt> 
<dd>It runs .NET applications.</dd>
</dl> <p>You specify the path to an application .dll file to run the application. To run the application means to find and execute the entry point, which in the case of console apps is the Main method. For example, dotnet myapp.dll runs the myapp application. See .NET application deployment to learn about deployment options.</p> <h2>OPTIONS</h2>
<p>Different options are available for:</p>
<dl> 
<dt>•</dt> 
<dd>Displaying information about the environment.</dd> 
<dt>•</dt> 
<dd>Running a command.</dd> 
<dt>•</dt> 
<dd>Running an application.</dd>
</dl> <h3>Options for displaying environment information and available commands</h3>
<p>The following options are available when dotnet is used by itself, without specifying a command or an application to run. For example, dotnet --info or dotnet --version. They print out information about the environment.</p>
<dl> 
<dt>•</dt> 
<dd><b>--info</b><b></b></dd>
</dl> <p>Prints out detailed information about a .NET installation and the machine environment, such as the current operating system, and commit SHA of the .NET version.</p> <dl> 
<dt>•</dt> 
<dd><b>--version</b><b></b></dd>
</dl>
<p>Prints out the version of the .NET SDK used by dotnet commands, which may be affected by a <i>global.json</i> file. Available only when the SDK is installed.</p>
<dl> 
<dt>•</dt> 
<dd><b>--list-runtimes [--arch &lt;ARCH&gt;]</b><b></b></dd>
</dl> <p>Prints out a list of the installed .NET runtimes for the architecture of the invoked dotnet. An x86 version of dotnet lists only x86 runtimes, and an x64 version of dotnet lists only x64 runtimes.</p>
<p>.NET 10 and later versions support the --arch argument. If specified and not the same as the dotnet architecture, searches for a .NET installation of the specified architecture and prints out any runtimes installed there. Allowed values include arm64, x64, and x86. The dotnet/runtime repo has the full list of valid architecture values (https://github.com/dotnet/runtime/blob/1713d65316467e3eaf23514b6642eba5869f1b70/src/native/corehost/hostmisc/utils.cpp#L194-L205).</p> <dl> 
<dt>•</dt> 
<dd><b>--list-sdks [--arch &lt;ARCH&gt;]</b><b></b></dd>
</dl> <p>Prints out a list of the installed .NET SDKs for the architecture of the invoked dotnet. An x86 version of dotnet lists only x86 SDKs, and an x64 version of dotnet lists only x64 SDKs.</p>
<p>.NET 10 and later versions support the --arch argument. If specified and not the same as the dotnet architecture, searches for a .NET installation of the specified architecture and prints out any SDKs installed there. Allowed values include arm64, x64, and x86. The dotnet/runtime repo has the full list of valid architecture values (https://github.com/dotnet/runtime/blob/1713d65316467e3eaf23514b6642eba5869f1b70/src/native/corehost/hostmisc/utils.cpp#L194-L205).</p> <dl> 
<dt>•</dt> 
<dd><b>-?|-h|--help</b><b></b></dd>
</dl> <p>Prints out a list of available commands.</p> <h3>Options for running a command</h3>
<p>The following options are for dotnet with a command. For example, dotnet build --help or dotnet build --verbosity diagnostic.</p>
<dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output.</p> <dl> 
<dt>•</dt> 
<dd><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></dd>
</dl> <p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. Not supported in every command. See specific command page to determine if this option is available.</p> <dl> 
<dt>•</dt> 
<dd><b>-?|-h|--help</b><b></b></dd>
</dl> <p>Prints out documentation for a given command. For example, dotnet build --help displays help for the build command.</p> <dl> 
<dt>•</dt> 
<dd><b>command options</b><b></b></dd>
</dl> <p>Each command defines options specific to that command. See specific command page for a list of available options.</p> <h3>Options for running an application</h3>
<p>The following options are available when dotnet runs an application. For example, dotnet --roll-forward Major myapp.dll.</p>
<dl> 
<dt>•</dt> 
<dd><b>--additionalprobingpath &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path containing probing policy and assemblies to probe. Repeat the option to specify multiple paths.</p> <dl> 
<dt>•</dt> 
<dd><b>--additional-deps &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path to an additional <i>.deps.json</i> file. A <i>deps.json</i> file contains a list of dependencies, compilation dependencies, and version information used to address assembly conflicts. For more information, see Runtime Configuration Files (https://github.com/dotnet/sdk/blob/main/documentation/specs/runtime-configuration-file.md) on GitHub.</p> <dl> 
<dt>•</dt> 
<dd><b>--roll-forward &lt;SETTING&gt;</b><b></b></dd>
</dl> <p>Controls how roll forward is applied to the app. The SETTING can be one of the following values. If not specified, Minor is the default.</p>
<dl> 
<dt>•</dt> 
<dd>LatestPatch - Roll forward to the highest patch version. This disables minor version roll forward.</dd> 
<dt>•</dt> 
<dd>Minor - Roll forward to the lowest higher minor version, if requested minor version is missing. If the requested minor version is present, then the LatestPatch policy is used.</dd> 
<dt>•</dt> 
<dd>Major - Roll forward to lowest higher major version, and lowest minor version, if requested major version is missing. If the requested major version is present, then the Minor policy is used.</dd> 
<dt>•</dt> 
<dd>LatestMinor - Roll forward to highest minor version, even if requested minor version is present. Intended for component hosting scenarios.</dd> 
<dt>•</dt> 
<dd>LatestMajor - Roll forward to highest major and highest minor version, even if requested major is present. Intended for component hosting scenarios.</dd> 
<dt>•</dt> 
<dd>Disable - Don’t roll forward. Only bind to specified version. This policy isn’t recommended for general use because it disables the ability to roll forward to the latest patches. This value is only recommended for testing.</dd>
</dl>
<p>With the exception of Disable, all settings will use the highest available patch version.</p>
<p>Roll forward behavior can also be configured in a project file property, a runtime configuration file property, and an environment variable. For more information, see Major-version runtime roll forward.</p> <dl> 
<dt>•</dt> 
<dd><b>--fx-version &lt;VERSION&gt;</b><b></b></dd>
</dl> <p>Version of the .NET runtime to use to run the application.</p>
<p>This option overrides the version of the first framework reference in the application’s .runtimeconfig.json file. This means it only works as expected if there’s just one framework reference. If the application has more than one framework reference, using this option may cause errors.</p> <h3>Options for running an application with the exec command</h3>
<p>The following options are available only when dotnet runs an application by using the exec command. For example, dotnet exec --runtimeconfig myapp.runtimeconfig.json myapp.dll.</p>
<dl> 
<dt>•</dt> 
<dd><b>--depsfile &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path to a <i>deps.json</i> file. A <i>deps.json</i> file is a configuration file that contains information about dependencies necessary to run the application. This file is generated by the .NET SDK.</p> <dl> 
<dt>•</dt> 
<dd><b>--runtimeconfig &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Path to a <i>runtimeconfig.json</i> file. A <i>runtimeconfig.json</i> file contains runtime settings and is typically named <i>&lt;applicationname&gt;.runtimeconfig.json</i>. For more information, see .NET runtime configuration settings.</p> <h3>dotnet commands</h3> <h3>General</h3>
<table> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function</td> </tr> <tr> <td>dotnet build</td> <td>Builds a .NET application.</td> </tr> <tr> <td>dotnet build-server</td> <td>Interacts with servers started by a build.</td> </tr> <tr> <td>dotnet clean</td> <td>Clean build outputs.</td> </tr> <tr> <td>dotnet exec</td> <td>Runs a .NET application.</td> </tr> <tr> <td>dotnet help</td> <td>Shows more detailed documentation online for the command.</td> </tr> <tr> <td>dotnet msbuild</td> <td>Provides access to the MSBuild command line.</td> </tr> <tr> <td>dotnet new</td> <td>Initializes a C# or F# project for a given template.</td> </tr> <tr> <td>dotnet pack</td> <td>Creates a NuGet package of your code.</td> </tr> <tr> <td>dotnet publish</td> <td>Publishes a .NET framework-dependent or self-contained application.</td> </tr> <tr> <td>dotnet restore</td> <td>Restores the dependencies for a given application.</td> </tr> <tr> <td>dotnet run</td> <td>Runs the application from source.</td> </tr> <tr> <td>dotnet sdk check</td> <td>Shows up-to-date status of installed SDK and Runtime versions.</td> </tr> <tr> <td>dotnet sln</td> <td>Options to add, remove, and list projects in a solution file.</td> </tr> <tr> <td>dotnet store</td> <td>Stores assemblies in the runtime package store.</td> </tr> <tr> <td>dotnet test</td> <td>Runs tests using a test runner.</td> </tr>
</table> <h3>Project references</h3>
<table> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function</td> </tr> <tr> <td>dotnet reference add</td> <td>Adds a project reference.</td> </tr> <tr> <td>dotnet reference list</td> <td>Lists project references.</td> </tr> <tr> <td>dotnet reference remove</td> <td>Removes a project reference.</td> </tr>
</table> <h3>NuGet packages</h3>
<table> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function</td> </tr> <tr> <td>dotnet package add</td> <td>Adds a NuGet package.</td> </tr> <tr> <td>dotnet package list</td> <td>Lists NuGet packages.</td> </tr> <tr> <td>dotnet package remove</td> <td>Removes a NuGet package.</td> </tr> <tr> <td>dotnet package search</td> <td>Searches for a NuGet package.</td> </tr>
</table> <h3>NuGet commands</h3>
<table> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function</td> </tr> <tr> <td>dotnet nuget delete</td> <td>Deletes or unlists a package from the server.</td> </tr> <tr> <td>dotnet nuget push</td> <td>Pushes a package to the server and publishes it.</td> </tr> <tr> <td>dotnet nuget locals</td> <td>Clears or lists local NuGet resources such as http-request cache, temporary cache, or machine-wide global packages folder.</td> </tr> <tr> <td>dotnet nuget add source</td> <td>Adds a NuGet source.</td> </tr> <tr> <td>dotnet nuget disable source</td> <td>Disables a NuGet source.</td> </tr> <tr> <td>dotnet nuget enable source</td> <td>Enables a NuGet source.</td> </tr> <tr> <td>dotnet nuget list source</td> <td>Lists all configured NuGet sources.</td> </tr> <tr> <td>dotnet nuget remove source</td> <td>Removes a NuGet source.</td> </tr> <tr> <td>dotnet nuget update source</td> <td>Updates a NuGet source.</td> </tr>
</table> <h3>Workload commands</h3>
<table> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function</td> </tr> <tr> <td>dotnet workload clean</td> <td>Removes workload components.</td> </tr> <tr> <td>dotnet workload config</td> <td>Enables or disables workload-set update mode.</td> </tr> <tr> <td>dotnet workload history</td> <td>Shows all workload installation actions.</td> </tr> <tr> <td>dotnet workload install</td> <td>Installs an optional workload.</td> </tr> <tr> <td>dotnet workload list</td> <td>Lists all installed workloads.</td> </tr> <tr> <td>dotnet workload repair</td> <td>Repairs all installed workloads.</td> </tr> <tr> <td>dotnet workload restore</td> <td>Restore workloads required for a project.</td> </tr> <tr> <td>dotnet workload search</td> <td>List selected workloads or all available workloads.</td> </tr> <tr> <td>dotnet workload uninstall</td> <td>Uninstalls a workload.</td> </tr> <tr> <td>dotnet workload update</td> <td>Reinstalls all installed workloads.</td> </tr>
</table> <h3>Global, tool-path, and local tools commands</h3>
<p>Tools are console applications that are installed from NuGet packages and are invoked from the command prompt. You can write tools yourself or install tools written by third parties. Tools are also known as global tools, tool-path tools, and local tools. For more information, see .NET tools overview.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function</td> </tr> <tr> <td>dotnet tool install</td> <td>Installs a tool on your machine.</td> </tr> <tr> <td>dotnet tool list</td> <td>Lists all global, tool-path, or local tools currently installed on your machine.</td> </tr> <tr> <td>dotnet tool search</td> <td>Searches NuGet.org for tools that have the specified search term in their name or metadata.</td> </tr> <tr> <td>dotnet tool uninstall</td> <td>Uninstalls a tool from your machine.</td> </tr> <tr> <td>dotnet tool update</td> <td>Updates a tool that is installed on your machine.</td> </tr>
</table> <h3>Additional tools</h3>
<p>The following additional tools are available as part of the .NET SDK:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Tool</td> <td>Function</td> </tr> <tr> <td>dev-certs</td> <td>Creates and manages development certificates.</td> </tr> <tr> <td>ef</td> <td>Entity Framework Core command-line tools.</td> </tr> <tr> <td>user-secrets</td> <td>Manages development user secrets.</td> </tr> <tr> <td>watch</td> <td>A file watcher that restarts or hot reloads an application when it detects changes in the source code.</td> </tr>
</table>
<p>For more information about each tool, type dotnet &lt;tool-name&gt; --help.</p> <h2>EXAMPLES</h2>
<p>Create a new .NET console application:</p>
<dl> 
 
<dd> <pre>dotnet new console
    </pre> </dd>
</dl>
<p>Build a project and its dependencies in a given directory:</p>
<dl> 
 
<dd> <pre>dotnet build
    </pre> </dd>
</dl>
<p>Run an application:</p>
<dl> 
 
<dd> <pre>dotnet exec myapp.dll
    </pre> </dd> 
 
<dd> <pre>dotnet myapp.dll
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Environment variables used by .NET SDK, .NET CLI, and .NET runtime</dd> 
<dt>•</dt> 
<dd>Runtime Configuration Files (https://github.com/dotnet/sdk/blob/main/documentation/specs/runtime-configuration-file.md)</dd> 
<dt>•</dt> 
<dd>.NET runtime configuration settings</dd>
</dl>
