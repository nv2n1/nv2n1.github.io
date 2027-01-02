---
title: "dotnet-build(1)"
name: "dotnet-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-build/"
description: "dotnet-build – Builds a project, solution, or file-based app and all of its dependencies."
---

<h2>dotnet build</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-build - Builds a project, solution, or file-based app and all of its dependencies.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet build [&lt;PROJECT&gt;|&lt;SOLUTION&gt;|&lt;FILE&gt;] [-a|--arch &lt;ARCHITECTURE&gt;]
    [--artifacts-path &lt;ARTIFACTS_DIR&gt;]  [-bl|--binaryLogger:&lt;FILE&gt;]
    [-c|--configuration &lt;CONFIGURATION&gt;] [--disable-build-servers]
    [-f|--framework &lt;FRAMEWORK&gt;] [--force] [--interactive]
    [--no-dependencies] [--no-incremental] [--no-restore] [--nologo]
    [--no-self-contained] [-o|--output &lt;OUTPUT_DIRECTORY&gt;] [--os &lt;OS&gt;]
    [-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;] [-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;]
    [--sc|--self-contained] [--source &lt;SOURCE&gt;] [-t|--target:&lt;TARGET&gt;]
    [--tl:[auto|on|off]] [ --ucr|--use-current-runtime]
    [-v|--verbosity &lt;LEVEL&gt;] [--version-suffix &lt;VERSION_SUFFIX&gt;]
dotnet build -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet build command builds the project, solution, or file-based app and its dependencies into a set of binaries. The binaries include the project’s code in Intermediate Language (IL) files with a <i>.dll</i> extension. Depending on the project type and settings, other files may be included, such as:</p>
<dl> 
<dt>•</dt> 
<dd>An executable that can be used to run the application.</dd> 
<dt>•</dt> 
<dd>Symbol files used for debugging with a <i>.pdb</i> extension.</dd> 
<dt>•</dt> 
<dd>A <i>.deps.json</i> file, which lists the dependencies of the application or library.</dd> 
<dt>•</dt> 
<dd>A <i>.runtimeconfig.json</i> file, which specifies the shared runtime and its version for an application.</dd> 
<dt>•</dt> 
<dd>Other libraries that the project depends on (via project references or NuGet package references).</dd>
</dl>
<p>For executable projects targeting .NET Core 3.0 and later, library dependencies are copied to the output folder. This means that if there isn’t any other publish-specific logic (such as Web projects have), the build output should be deployable.</p> <h3>Implicit restore</h3>
<p>Building requires the <i>project.assets.json</i> file, which lists the dependencies of your application. The file is created when dotnet restore is executed. Without the assets file in place, the tooling can’t resolve reference assemblies, which results in errors.</p>
<p>You don’t have to run dotnet restore because it’s run implicitly by all commands that require a restore to occur, such as dotnet new, dotnet build, dotnet run, dotnet test, dotnet publish, and dotnet pack. To disable implicit restore, use the --no-restore option.</p>
<p>The dotnet restore command is still useful in certain scenarios where explicitly restoring makes sense, such as continuous integration builds in Azure DevOps Services or in build systems that need to explicitly control when the restore occurs.</p>
<p>For information about how to manage NuGet feeds, see the dotnet restore documentation.</p>
<p>This command supports the dotnet restore options when passed in the long form (for example, --source). Short form options, such as -s, are not supported.</p> <h3>Executable or library output</h3>
<p>Whether the project is executable or not is determined by the &lt;OutputType&gt; property in the project file. The following example shows a project that produces executable code:</p>
<dl> 
 
<dd> <pre>&lt;PropertyGroup&gt;
  &lt;OutputType&gt;Exe&lt;/OutputType&gt;
&lt;/PropertyGroup&gt;
    </pre> </dd>
</dl>
<p>To produce a library, omit the &lt;OutputType&gt; property or change its value to Library. The IL DLL for a library doesn’t contain entry points and can’t be executed.</p> <h3>MSBuild</h3>
<p>dotnet build uses MSBuild to build the project, solution, or file-based app. It supports both parallel and incremental builds. For more information, see Incremental Builds.</p>
<p>In addition to its options, the dotnet build command accepts MSBuild options, such as -p for setting properties or -l to define a logger. For more information about these options, see the MSBuild Command-Line Reference. Or you can also use the dotnet msbuild command.</p> <p>When dotnet build is run automatically by dotnet run, arguments like -property:property=value aren’t respected.</p> <p>Running dotnet build is equivalent to running dotnet msbuild -restore; however, the default verbosity of the output is different.</p> <h3>Workload manifest downloads</h3>
<p>When you run this command, it initiates an asynchronous background download of advertising manifests for workloads. If the download is still running when this command finishes, the download is stopped. For more information, see Advertising manifests.</p> <h2>ARGUMENTS</h2>
<p>PROJECT | SOLUTION | FILE</p>
<p>The project or solution or C# (file-based app) file to operate on. If a file isn’t specified, MSBuild searches the current directory for a project or solution.</p>
<dl> 
<dt>•</dt> 
<dd>PROJECT is the path and filename of a C#, F#, or Visual Basic project file, or the path to a directory that contains a C#, F#, or Visual Basic project file.</dd> 
<dt>•</dt> 
<dd>SOLUTION is the path and filename of a solution file (<i>.sln</i> or <i>.slnx</i> extension), or the path to a directory that contains a solution file.</dd> 
<dt>•</dt> 
<dd>FILE is an argument added in .NET 10. The path and filename of a file-based app. File-based apps are contained within a single file that is built and run without a corresponding project (<i>.csproj</i>) file. For more information, see Build file-based C# apps.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-a|--arch &lt;ARCHITECTURE&gt;</b><b></b></p>
<p>Specifies the target architecture. This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --arch x86 sets the RID to win-x86. If you use this option, don’t use the -r|--runtime option. Available since .NET 6 Preview 7.</p>
<p><b>--artifacts-path &lt;ARTIFACTS_DIR&gt;</b><b></b></p>
<p>All build output files from the executed command will go in subfolders under the specified path, separated by project. For more information see Artifacts Output Layout. This option and the value provided must be explicitly cascaded in any dotnet command that depends on the output of another dotnet command, for example, when using dotnet build --no-restore and dotnet publish --no-build. Available since .NET 8 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>-bl|--binaryLogger:&lt;FILE&gt;</b><b></b></dd>
</dl> <p>Enables the binary logger and optionally specifies the output file name.</p>
<p>If no file name is provided, the default is msbuild.binlog in the current directory.</p>
<p>The binary log contains detailed build information and can be opened with the MSBuild Structured Log Viewer (https://msbuildlog.com).</p>
<dl> 
 
<dd> <pre>dotnet build -bl
dotnet build -bl:build-log.binlog
    </pre> </dd>
</dl> <p><b>-c|--configuration &lt;CONFIGURATION&gt;</b><b></b></p>
<p>Defines the build configuration. The default for most projects is Debug, but you can override the build configuration settings in your project.</p>
<p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Compiles for a specific framework. The framework must be defined in the project file. Examples: net7.0, net462.</p> <dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Forces all dependencies to be resolved even if the last restore was successful. Specifying this flag is the same as deleting the <i>project.assets.json</i> file.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--no-dependencies</b><b></b></dd>
</dl> <p>Ignores project-to-project (P2P) references and only builds the specified root project.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-incremental</b><b></b></dd>
</dl> <p>Marks the build as unsafe for incremental build. This flag turns off incremental compilation and forces a clean rebuild of the project’s dependency graph.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-restore</b><b></b></dd>
</dl> <p>Doesn’t execute an implicit restore during build.</p> <dl> 
<dt>•</dt> 
<dd><b>--nologo</b><b></b></dd>
</dl> <p>Doesn’t display the startup banner or the copyright message.</p> <p><b>--no-self-contained</b><b></b></p>
<p>Publish your application as a framework-dependent application. A compatible .NET runtime must be installed on the target machine to run your application.</p>
<dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Directory in which to place the built binaries. If not specified, the default path is ./bin/&lt;configuration&gt;/&lt;framework&gt;/. For projects with multiple target frameworks (via the TargetFrameworks property), you also need to define --framework when you specify this option.</p>
<dl> 
<dt>•</dt> 
<dd>.NET 7.0.200 SDK and later</dd>
</dl> <p>If you specify the --output option when running this command on a solution, the CLI will emit a warning (an error in 7.0.200) due to the unclear semantics of the output path. The --output option is disallowed because all outputs of all built projects would be copied into the specified directory, which isn’t compatible with multi-targeted projects, as well as projects that have different versions of direct and transitive dependencies. For more information, see Solution-level --output option no longer valid for build-related commands.</p> <p><b>--os &lt;OS&gt;</b><b></b></p>
<p>Specifies the target operating system (OS). This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --os linux sets the RID to linux-x64. If you use this option, don’t use the -r|--runtime option. Available since .NET 6.</p>
<dl> 
<dt>•</dt> 
<dd><b>-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;</b><b></b></dd>
</dl> <p>Sets one or more MSBuild properties. Specify multiple properties delimited by semicolons or by repeating the option:</p>
<dl> 
 
<dd> <pre>--property:&lt;NAME1&gt;=&lt;VALUE1&gt;;&lt;NAME2&gt;=&lt;VALUE2&gt;
--property:&lt;NAME1&gt;=&lt;VALUE1&gt; --property:&lt;NAME2&gt;=&lt;VALUE2&gt;
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>Specifies the target runtime. For a list of Runtime Identifiers (RIDs), see the RID catalog. If you use this option with .NET 6 SDK, use --self-contained or --no-self-contained also. If not specified, the default is to build for the current OS and architecture.</p> <p><b>--sc|--self-contained</b><b></b></p>
<p>Publish the .NET runtime with your application so the runtime doesn’t need to be installed on the target machine.</p>
<dl> 
<dt>•</dt> 
<dd><b>--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>The URI of the NuGet package source to use during the restore operation.</p> <dl> 
<dt>•</dt> 
<dd><b>-t|--target:&lt;TARGET&gt;</b><b></b></dd>
</dl> <p>Specifies one or more MSBuild targets to run during the build instead of the default target. Specify multiple targets by separating them with a semicolon or comma, or by repeating the option for each target. Corresponds to the MSBuild -target option. Common targets include Build (default), Clean, and Rebuild. For more information, see MSBuild Targets.</p>
<dl> 
 
<dd> <pre>dotnet build -t:&quot;Clean;RunTests&quot;
dotnet build -t:Clean -t:GenerateApiClients
dotnet build -t:RunCodeGeneration
    </pre> </dd>
</dl> <p><b>--tl:[auto|on|off]</b><b></b></p>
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
<p><b>--ucr|--use-current-runtime</b><b></b></p>
<p>Use the current runtime as the target runtime.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>--version-suffix &lt;VERSION_SUFFIX&gt;</b><b></b></dd>
</dl> <p>Sets the value of the $(VersionSuffix) property to use when building the project. This only works if the $(Version) property isn’t set. Then, $(Version) is set to the $(VersionPrefix) combined with the $(VersionSuffix), separated by a dash.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Build a project and its dependencies:</dd>
<dd> <pre>dotnet build
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Build a file-based app:</dd>
<dd> <pre>dotnet build MyProject.cs
    </pre> </dd></dl>
<p>File-based app support was added in .NET SDK 10.0.100.</p> <dl> 
<dt>•</dt> 
<dd>Build a project and its dependencies using Release configuration:</dd>
<dd> <pre>dotnet build --configuration Release
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Build a project and its dependencies for a specific runtime (in this example, Linux):</dd>
<dd> <pre>dotnet build --runtime linux-x64
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Build the project and use the specified NuGet package source during the restore operation:</dd>
<dd> <pre>dotnet build --source c:\packages\mypackages
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Build the project and set version 1.2.3.4 as a build parameter using the -p MSBuild option:</dd>
<dd> <pre>dotnet build -p:Version=1.2.3.4
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the Clean target to remove previous build outputs:</dd>
<dd> <pre>dotnet build -t:Clean
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the Clean target using the equivalent space-separated syntax:</dd>
<dd> <pre>dotnet build -t Clean
    </pre> </dd></dl>
