---
title: "dotnet-pack(1)"
name: "dotnet-pack"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-pack/"
description: "dotnet-pack – Packs the code into a NuGet package."
---

<h2>dotnet pack</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-pack - Packs the code into a NuGet package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet pack [&lt;PROJECT&gt;|&lt;SOLUTION&gt;|&lt;NUSPEC&gt;|&lt;FILE&gt;]
    [--artifacts-path &lt;ARTIFACTS_DIR&gt;] [-c|--configuration &lt;CONFIGURATION&gt;]
    [--disable-build-servers] [--force] [--include-source] [--include-symbols]
    [--interactive] [--no-build] [--no-dependencies] [--no-restore] [--nologo]
    [-o|--output &lt;OUTPUT_DIRECTORY&gt;] [-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;]
    [--runtime &lt;RUNTIME_IDENTIFIER&gt;]
    [-s|--serviceable] [--tl:[auto|on|off]] [-v|--verbosity &lt;LEVEL&gt;]
    [--version &lt;VERSION&gt;] [--version-suffix &lt;VERSION_SUFFIX&gt;]
dotnet pack -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet pack command builds the project and creates NuGet packages. The result of this command is a NuGet package (that is, a <i>.nupkg</i> file).</p>
<p>Starting with .NET 10, you can also pass a <i>.nuspec</i> file or a file-based app (<i>.cs</i> file) directly as the argument. When you pass a <i>.nuspec</i> file, dotnet pack creates the package from the <i>.nuspec</i> file without requiring a project file and without running MSBuild. When you pass a file-based app, dotnet pack packs it without a project file.</p>
<p>If you want to generate a package that contains the debug symbols, you have two options available:</p>
<dl> 
<dt>•</dt> 
<dd>--include-symbols - it creates the symbols package.</dd> 
<dt>•</dt> 
<dd>--include-source - it creates the symbols package with a src folder inside containing the source files.</dd>
</dl>
<p>NuGet dependencies of the packed project are added to the <i>.nuspec</i> file, so they’re properly resolved when the package is installed. If the packed project has references to other projects, the other projects aren’t included in the package. Currently, you must have a package per project if you have project-to-project dependencies.</p>
<p>By default, dotnet pack builds the project first. If you wish to avoid this behavior, pass the --no-build option. This option is often useful in Continuous Integration (CI) build scenarios where you know the code was previously built.</p> <p>In some cases, the implicit build cannot be performed. This can occur when GeneratePackageOnBuild is set, to avoid a cyclic dependency between build and pack targets. The build can also fail if there is a locked file or other issue.</p> <p>Web projects aren’t packable.</p> <h3>Implicit restore</h3>
<p>You don’t have to run dotnet restore because it’s run implicitly by all commands that require a restore to occur, such as dotnet new, dotnet build, dotnet run, dotnet test, dotnet publish, and dotnet pack. To disable implicit restore, use the --no-restore option.</p>
<p>The dotnet restore command is still useful in certain scenarios where explicitly restoring makes sense, such as continuous integration builds in Azure DevOps Services or in build systems that need to explicitly control when the restore occurs.</p>
<p>For information about how to manage NuGet feeds, see the dotnet restore documentation.</p>
<p>This command supports the dotnet restore options when passed in the long form (for example, --source). Short form options, such as -s, are not supported.</p> <h3>Workload manifest downloads</h3>
<p>When you run this command, it initiates an asynchronous background download of advertising manifests for workloads. If the download is still running when this command finishes, the download is stopped. For more information, see Advertising manifests.</p> <h2>ARGUMENTS</h2>
<p>PROJECT | SOLUTION | NUSPEC | FILE</p>
<p>The project, solution, <i>.nuspec</i> file, or file-based app to pack.</p>
<dl> 
<dt>•</dt> 
<dd>PROJECT is the path to a .csproj, .vbproj, or .fsproj file, or to a directory containing a project file.</dd> 
<dt>•</dt> 
<dd>SOLUTION is the path to a solution file (.sln or .slnx extension), or to a directory containing a solution file.</dd> 
<dt>•</dt> 
<dd>NUSPEC is the path to a .nuspec file. Available starting in .NET 10.</dd> 
<dt>•</dt> 
<dd>FILE is the path to a file-based app (a C# file without a corresponding project file). Available starting in .NET 10. For more information, see Build file-based C# apps.</dd>
</dl> <p>If not specified, the command searches the current directory for a project or solution file.</p> <h2>OPTIONS</h2>
<p><b>--artifacts-path &lt;ARTIFACTS_DIR&gt;</b><b></b></p>
<p>All build output files from the executed command will go in subfolders under the specified path, separated by project. For more information see Artifacts Output Layout. This option and the value provided must be explicitly cascaded in any dotnet command that depends on the output of another dotnet command, for example, when using dotnet build --no-restore and dotnet publish --no-build. Available since .NET 8 SDK.</p>
<p><b>-c|--configuration &lt;CONFIGURATION&gt;</b><b></b></p>
<p>Defines the build configuration. If you’re developing with the .NET 8 SDK or a later version, the command uses the Release configuration by default for projects whose TargetFramework is set to net8.0 or a later version. The default build configuration is Debug for earlier versions of the SDK and for earlier target frameworks. You can override the default in project settings or by using this option. For more information, see `dotnet publish' uses Release configuration and `dotnet pack' uses Release configuration.</p>
<p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Forces all dependencies to be resolved even if the last restore was successful. Specifying this flag is the same as deleting the <i>project.assets.json</i> file.</p> <dl> 
<dt>•</dt> 
<dd><b>--include-source</b><b></b></dd>
</dl> <p>Includes the debug symbols NuGet packages in addition to the regular NuGet packages in the output directory. The sources files are included in the src folder within the symbols package.</p> <dl> 
<dt>•</dt> 
<dd><b>--include-symbols</b><b></b></dd>
</dl> <p>Includes the debug symbols NuGet packages in addition to the regular NuGet packages in the output directory.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--no-build</b><b></b></dd>
</dl> <p>Doesn’t build the project before packing. It also implicitly sets the --no-restore flag.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-dependencies</b><b></b></dd>
</dl> <p>Ignores project-to-project references and only restores the root project.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-restore</b><b></b></dd>
</dl> <p>Doesn’t execute an implicit restore when running the command.</p> <dl> 
<dt>•</dt> 
<dd><b>--nologo</b><b></b></dd>
</dl> <p>Doesn’t display the startup banner or the copyright message.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Places the built packages in the directory specified.</p>
<dl> 
<dt>•</dt> 
<dd>.NET 7.0.200 SDK</dd>
</dl> <p>In the 7.0.200 SDK, if you specify the --output option when running this command on a solution, the CLI will emit an error. This is a regression and was fixed in 7.0.201 and later versions of the .NET SDK.</p> <dl> 
<dt>•</dt> 
<dd><b>-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;</b><b></b></dd>
</dl> <p>Sets one or more MSBuild properties. When packing a <i>.nuspec</i> file directly, the properties are used for token replacement in the <i>.nuspec</i> file rather than as MSBuild properties. Specify multiple properties delimited by semicolons or by repeating the option:</p>
<dl> 
 
<dd> <pre>--property:&lt;NAME1&gt;=&lt;VALUE1&gt;;&lt;NAME2&gt;=&lt;VALUE2&gt;
--property:&lt;NAME1&gt;=&lt;VALUE1&gt; --property:&lt;NAME2&gt;=&lt;VALUE2&gt;
    </pre> </dd>
</dl>
<p>For more information, see NuGet pack target properties and MSBuild command-line reference.</p> <dl> 
<dt>•</dt> 
<dd><b>--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>Specifies the target runtime to restore packages for. For a list of Runtime Identifiers (RIDs), see the RID catalog.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--serviceable</b><b></b></dd>
</dl> <p>Sets the serviceable flag in the package. For more information, see .NET Blog: .NET Framework 4.5.1 Supports Microsoft Security Updates for .NET NuGet Libraries (https://aka.ms/nupkgservicing).</p> <p><b>--tl:[auto|on|off]</b><b></b></p>
<p>Specifies whether <i>Terminal Logger</i> should be used for the build output. The default is auto, which first verifies the environment before enabling terminal logging. The environment check verifies that the terminal is capable of using modern output features and isn’t using a redirected standard output before enabling the new logger. on skips the environment check and enables terminal logging. off skips the environment check and uses the default console logger.</p>
<p>Terminal Logger shows you the restore phase followed by the build phase. During each phase, the currently building projects appear at the bottom of the terminal. Each project that’s building outputs both the MSBuild target currently being built and the amount of time spent on that target. You can search this information to learn more about the build. When a project is finished building, a single “build completed” section is written that captures:</p>
<dl> 
<dt>•</dt> 
<dd>The name of the built project.</dd> 
<dt>•</dt> 
<dd>The target framework (if multi-targeted).</dd> 
<dt>•</dt> 
<dd>The status of that build.</dd> 
<dt>•</dt> 
<dd>The primary output of that build (which is hyperlinked).</dd> 
<dt>•</dt> 
<dd>Any diagnostics generated for that project.</dd>
</dl>
<p>This option is available starting in .NET 8.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>--version &lt;VERSION&gt;</b><b></b></dd>
</dl> <p>The version of the package to create. When packing a <i>.nuspec</i> file, overrides the version number in the <i>.nuspec</i> file.</p> <p>Available starting in .NET 10.</p> <dl> 
<dt>•</dt> 
<dd><b>--version-suffix &lt;VERSION_SUFFIX&gt;</b><b></b></dd>
</dl> <p>Defines the value for the VersionSuffix MSBuild property. The effect of this property on the package version depends on the values of the Version and VersionPrefix properties, as shown in the following table:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Properties with values</td> <td>Package version</td> </tr> <tr> <td>None</td> <td>1.0.0</td> </tr> <tr> <td>Version</td> <td>$(Version)</td> </tr> <tr> <td>VersionPrefix only</td> <td>$(VersionPrefix)</td> </tr> <tr> <td>VersionSuffix only</td> <td>1.0.0-$(VersionSuffix)</td> </tr> <tr> <td>VersionPrefix and VersionSuffix</td> <td>$(VersionPrefix)-$(VersionSuffix)</td> </tr>
</table>
<p>If you want to use --version-suffix, specify VersionPrefix and not Version in the project file. For example, if VersionPrefix is 0.1.2 and you pass --version-suffix rc.1 to dotnet pack, the package version will be 0.1.2-rc.1.</p>
<p>If Version has a value and you pass --version-suffix to dotnet pack, the value specified for --version-suffix is ignored.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Pack the project in the current directory:</dd>
<dd> <pre>dotnet pack
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the app1 project:</dd>
<dd> <pre>dotnet pack ~/projects/app1/project.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the project in the current directory and place the resulting packages into the nupkgs folder:</dd>
<dd> <pre>dotnet pack --output nupkgs
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the project in the current directory into the nupkgs folder and skip the build step:</dd>
<dd> <pre>dotnet pack --no-build --output nupkgs
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>With the project’s version suffix configured as &lt;VersionSuffix&gt;$(VersionSuffix)&lt;/VersionSuffix&gt; in the <i>.csproj</i> file, pack the current project and update the resulting package version with the given suffix:</dd>
<dd> <pre>dotnet pack --version-suffix &quot;ci-1234&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Set the package version to 2.1.0 with the PackageVersion MSBuild property:</dd>
<dd> <pre>dotnet pack -p:PackageVersion=2.1.0
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the project for a specific target framework:</dd>
<dd> <pre>dotnet pack -p:TargetFrameworks=net45
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the project and use a specific runtime (Windows) for the restore operation:</dd>
<dd> <pre>dotnet pack --runtime win-x64
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the project in the current directory into a deterministic package (.NET 10.0.400 and later):</dd>
<dd> <pre>dotnet pack -p:Deterministic=true -p:DeterministicTimestamp=&quot;2026-12-19T16:39:57-08:00&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack the project using a <i>.nuspec</i> file (MSBuild project-based approach):</dd>
<dd> <pre>dotnet pack ~/projects/app1/project.csproj -p:NuspecFile=~/projects/app1/project.nuspec -p:NuspecBasePath=~/projects/app1/nuget
    </pre> </dd></dl>
<p>For information about how to use NuspecFile, NuspecBasePath, and NuspecProperties, see the following resources:</p>
<dl> 
<dt>•</dt> 
<dd>Packing using a .nuspec</dd> 
<dt>•</dt> 
<dd>Advanced extension points to create customized package</dd> 
<dt>•</dt> 
<dd>Global properties</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Pack a <i>.nuspec</i> file directly, without a project file (.NET 10 and later):</dd>
<dd> <pre>dotnet pack MyPackage.nuspec --output ./artifacts
```dotnetcli
dotnet pack MyPackage.nuspec --version 1.2.3 --output ./artifacts
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Pack a <i>.nuspec</i> file directly and use token replacement (.NET 10 and later):</dd>
<dd> <pre>dotnet pack MyPackage.nuspec --property:Version=1.2.3 --property:Configuration=Release --output ./artifacts
    </pre> </dd></dl>
