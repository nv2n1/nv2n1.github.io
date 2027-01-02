---
title: "dotnet-run(1)"
name: "dotnet-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-run/"
description: "dotnet-run – Runs source code without any explicit compile or launch commands."
---

<h2>dotnet run</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-run - Runs source code without any explicit compile or launch commands.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet run [&lt;applicationArguments&gt;]
  [-a|--arch &lt;ARCHITECTURE&gt;] [--artifacts-path &lt;ARTIFACTS_DIR&gt;]
  [-c|--configuration &lt;CONFIGURATION&gt;] [--disable-build-servers]
  [-e|--environment &lt;KEY=VALUE&gt;] [--file &lt;FILE_PATH&gt;]
  [-f|--framework &lt;FRAMEWORK&gt;] [--force] [--interactive]
  [-lp|--launch-profile &lt;NAME&gt;] [--no-build] [--no-cache]
  [--no-dependencies] [--no-launch-profile] [--no-restore] [--os &lt;OS&gt;]
  [-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;]
  [--project &lt;PATH&gt;] [-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;]
  [--sc|--self-contained] [--tl:[auto|on|off]] [-v|--verbosity &lt;LEVEL&gt;]
  [[--] [application arguments]]
dotnet run -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet run command provides a convenient option to run your application from the source code with one command. It’s useful for fast iterative development from the command line. The command depends on the dotnet build command to build the code. Any requirements for the build apply to dotnet run as well.</p>
<p>Output files are written into the default location, which is bin/&lt;configuration&gt;/&lt;target&gt;. For example if you have a netcoreapp2.1 application and you run dotnet run, the output is placed in bin/Debug/netcoreapp2.1. Files are overwritten as needed. Temporary files are placed in the obj directory.</p>
<p>If the project specifies multiple frameworks, executing dotnet run results in an error unless the -f|--framework &lt;FRAMEWORK&gt; option is used to specify the framework.</p>
<p>The dotnet run command is used in the context of projects, not built assemblies. If you’re trying to run a framework-dependent application DLL instead, you must use dotnet without a command. For example, to run myapp.dll, use:</p>
<dl> 
 
<dd> <pre>dotnet myapp.dll
    </pre> </dd>
</dl>
<p>For more information on the dotnet driver, see .NET CLI overview.</p>
<p>To run the application, the dotnet run command resolves the dependencies of the application that are outside of the shared runtime from the NuGet cache. Because it uses cached dependencies, it’s not recommended to use dotnet run to run applications in production. Instead, create a deployment using the dotnet publish command and deploy the published output.</p> <h3>Implicit restore</h3>
<p>You don’t have to run dotnet restore because it’s run implicitly by all commands that require a restore to occur, such as dotnet new, dotnet build, dotnet run, dotnet test, dotnet publish, and dotnet pack. To disable implicit restore, use the --no-restore option.</p>
<p>The dotnet restore command is still useful in certain scenarios where explicitly restoring makes sense, such as continuous integration builds in Azure DevOps Services or in build systems that need to explicitly control when the restore occurs.</p>
<p>For information about how to manage NuGet feeds, see the dotnet restore documentation.</p>
<p>This command supports the dotnet restore options when passed in the long form (for example, --source). Short form options, such as -s, are not supported.</p> <h3>Workload manifest downloads</h3>
<p>When you run this command, it initiates an asynchronous background download of advertising manifests for workloads. If the download is still running when this command finishes, the download is stopped. For more information, see Advertising manifests.</p> <h2>ARGUMENTS</h2>
<p>&lt;applicationArguments&gt;</p>
<p>Arguments passed to the application that is being run.</p>
<p>Any arguments that aren’t recognized by dotnet run are passed to the application. To separate arguments for dotnet run from arguments for the application, use the -- option.</p> <h3>Forward arguments to the application</h3>
<p>dotnet run forwards any token it doesn’t recognize to the application. The forwarded tokens keep their original order, but dotnet run first removes the options it understands. When a recognized option appears between an unrecognized option name and its value, removing the recognized option can change the meaning of the leftover tokens.</p>
<p>For example, the following command interleaves the recognized option --project between tokens the application is meant to receive:</p>
<dl> 
 
<dd> <pre>dotnet run --app-flag --app-name --project ConsoleApp.csproj A.txt
    </pre> </dd>
</dl>
<p>After dotnet run consumes --project ConsoleApp.csproj, the application receives --app-flag --app-name A.txt. The application then treats A.txt as the value of --app-name, which doesn’t match the original command line.</p>
<p>To avoid this ambiguity, place application arguments after a literal --:</p>
<dl> 
 
<dd> <pre>dotnet run --project ConsoleApp.csproj -- --app-flag --app-name A.txt
    </pre> </dd>
</dl>
<p>The -- separator marks every following token as an application argument, so dotnet run doesn’t reorder or reinterpret them. The separator also future-proofs scripts against new dotnet run options that might later match a token previously forwarded to the application.</p> <p>The same behavior applies to dotnet build and to dotnet test in Microsoft.Testing.Platform (MTP) mode, which forward unrecognized tokens to MSBuild or to the test application respectively. For more information about dotnet test, see Forward arguments to the test application.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--</b><b></b></dd>
</dl> <p>Delimits arguments to dotnet run from arguments for the application being run. All arguments after this delimiter are passed to the application run.</p> <p><b>-a|--arch &lt;ARCHITECTURE&gt;</b><b></b></p>
<p>Specifies the target architecture. This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --arch x86 sets the RID to win-x86. If you use this option, don’t use the -r|--runtime option. Available since .NET 6 Preview 7.</p>
<p><b>--artifacts-path &lt;ARTIFACTS_DIR&gt;</b><b></b></p>
<p>All build output files from the executed command will go in subfolders under the specified path, separated by project. For more information see Artifacts Output Layout. This option and the value provided must be explicitly cascaded in any dotnet command that depends on the output of another dotnet command, for example, when using dotnet build --no-restore and dotnet publish --no-build. Available since .NET 8 SDK.</p>
<p><b>-c|--configuration &lt;CONFIGURATION&gt;</b><b></b></p>
<p>Defines the build configuration. The default for most projects is Debug, but you can override the build configuration settings in your project.</p>
<p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>-e|--environment &lt;KEY=VALUE&gt;</b><b></b></dd>
</dl> <p>Sets the specified environment variable in the process that will be run by the command. The specified environment variable is <i>not</i> applied to the dotnet run process.</p>
<p>Environment variables passed through this option take precedence over ambient environment variables, System.CommandLine env directives, and environmentVariables from the chosen launch profile. For more information, see Environment variables.</p>
<p>(This option was added in .NET SDK 9.0.200.)</p> <dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Builds and runs the app using the specified framework. The framework must be specified in the project file.</p> <dl> 
<dt>•</dt> 
<dd><b>--file &lt;FILE_PATH&gt;</b><b></b></dd>
</dl> <p>The path to the file-based app to run. If a path isn’t specified, the current directory is used to find and run the file. For more information on file-based apps, see Build file-based C# apps.</p>
<p>On Unix, execute file-based apps directly using the filename by adding a shebang (#!) directive and setting the execute permission. For more information, see Unix shebang (#!) support.</p>
<p>Introduced in .NET SDK 10.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Forces all dependencies to be resolved even if the last restore was successful. Specifying this flag is the same as deleting the <i>project.assets.json</i> file.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>-lp|--launch-profile &lt;NAME&gt;</b><b></b></dd>
</dl> <p>The name of the launch profile (if any) to use when launching the application. Launch profiles are defined in the <i>launchSettings.json</i> file and are typically called Development, Staging, and Production. For more information, see Working with multiple environments.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-build</b><b></b></dd>
</dl> <p>Doesn’t build the project before running. It also implicitly sets the --no-restore flag.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-cache</b><b></b></dd>
</dl> <p>Skip up to date checks and always build the program before running.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-dependencies</b><b></b></dd>
</dl> <p>When restoring a project with project-to-project (P2P) references, restores the root project and not the references.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-launch-profile</b><b></b></dd>
</dl> <p>Doesn’t try to use <i>launchSettings.json</i> to configure the application.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-restore</b><b></b></dd>
</dl> <p>Doesn’t execute an implicit restore when running the command.</p> <p><b>--no-self-contained</b><b></b></p>
<p>Publish your application as a framework-dependent application. A compatible .NET runtime must be installed on the target machine to run your application.</p>
<p><b>--os &lt;OS&gt;</b><b></b></p>
<p>Specifies the target operating system (OS). This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --os linux sets the RID to linux-x64. If you use this option, don’t use the -r|--runtime option. Available since .NET 6.</p>
<dl> 
<dt>•</dt> 
<dd><b>--project &lt;PATH&gt;</b><b></b></dd>
</dl> <p>Specifies the path of the project file to run (folder name or full path). If not specified, it defaults to the current directory.</p>
<p>The -p abbreviation for --project is deprecated starting in .NET 6 SDK. For a limited time, -p can still be used for --project despite the deprecation warning. If the argument provided for the option doesn’t contain =, the command accepts -p as short for --project. Otherwise, the command assumes that -p is short for --property. This flexible use of -p for --project will be phased out in .NET 7.</p> <dl> 
<dt>•</dt> 
<dd><b>--property:&lt;NAME&gt;=&lt;VALUE&gt;</b><b></b></dd>
</dl> <p>Sets one or more MSBuild properties. Specify multiple properties delimited by semicolons or by repeating the option:</p>
<dl> 
 
<dd> <pre>--property:&lt;NAME1&gt;=&lt;VALUE1&gt;;&lt;NAME2&gt;=&lt;VALUE2&gt;
--property:&lt;NAME1&gt;=&lt;VALUE1&gt; --property:&lt;NAME2&gt;=&lt;VALUE2&gt;
    </pre> </dd>
</dl>
<p>The short form -p can be used for --property. If the argument provided for the option contains =, -p is accepted as short for --property. Otherwise, the command assumes that -p is short for --project.</p>
<p>To pass --property to the application rather than set an MSBuild property, provide the option after the -- syntax separator, for example:</p>
<dl> 
 
<dd> <pre>dotnet run -- --property name=value
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>Specifies the target runtime to restore packages for. For a list of Runtime Identifiers (RIDs), see the RID catalog.</p> <p><b>--sc|--self-contained</b><b></b></p>
<p>Publish the .NET runtime with your application so the runtime doesn’t need to be installed on the target machine.</p>
<p><b>--tl:[auto|on|off]</b><b></b></p>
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
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>There are four mechanisms by which environment variables can be applied to the launched application:</p>
<dl> 
<dt>1.</dt> 
<dd>Ambient environment variables from the operating system when the command is run.</dd> 
<dt>2.</dt> 
<dd>System.CommandLine env directives, like [env:key=value]. These apply to the entire dotnet run process, not just the project being run by dotnet run.</dd> 
<dt>3.</dt> 
<dd>environmentVariables from the chosen launch profile (-lp) in the project’s launchSettings.json file, if any. These apply to the project being run by dotnet run.</dd> 
<dt>4.</dt> 
<dd>-e|--environment CLI option values (added in .NET SDK version 9.0.200). These apply to the project being run by dotnet run.</dd>
</dl>
<p>The environment is constructed in the same order as this list, so the -e|--environment option has the highest precedence.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Run the project in the current directory:</dd>
<dd> <pre>dotnet run
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the specified file-based app in the current directory:</dd>
<dd> <pre>dotnet run --file ConsoleApp.cs
    </pre> </dd></dl>
<p>File-based app support was added in .NET SDK 10.0.100.</p> <dl> 
<dt>•</dt> 
<dd>Run the specified project:</dd>
<dd> <pre>dotnet run --project ./projects/proj1/proj1.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the project in the current directory, specifying Release configuration:</dd>
<dd> <pre>dotnet run --property:Configuration=Release
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the project in the current directory (the --help argument in this example is passed to the application, since the blank -- option is used):</dd>
<dd> <pre>dotnet run --configuration Release -- --help
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Restore dependencies and tools for the project in the current directory only showing minimal output and then run the project:</dd>
<dd> <pre>dotnet run --verbosity m
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Run the project in the current directory using the specified framework and pass arguments to the application:</dd>
<dd> <pre>dotnet run -f net6.0 -- arg1 arg2
    </pre> </dd></dl>
<p>In the following example, three arguments are passed to the application. One argument is passed using -, and two arguments are passed after --:</p>
<dl> 
 
<dd> <pre>dotnet run -f net6.0 -arg1 -- arg2 arg3
    </pre> </dd>
</dl>
