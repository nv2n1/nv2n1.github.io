---
title: "dotnet-clean(1)"
name: "dotnet-clean"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-clean/"
description: "dotnet-clean – Cleans the output of a project."
---

<h2>dotnet clean</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-clean - Cleans the output of a project.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet clean [&lt;PROJECT&gt;|&lt;SOLUTION&gt;|&lt;FILE&gt;] [--artifacts-path &lt;ARTIFACTS_DIR&gt;]
    [-c|--configuration &lt;CONFIGURATION&gt;]
    [-f|--framework &lt;FRAMEWORK&gt;] [--interactive]
    [--nologo] [-o|--output &lt;OUTPUT_DIRECTORY&gt;]
    [-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;] [--tl:[auto|on|off]]
    [-v|--verbosity &lt;LEVEL&gt;]
dotnet clean -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet clean command cleans the output of the previous build. It’s implemented as an MSBuild target, so the project is evaluated when the command is run. Only the outputs created during the build are cleaned. Both intermediate (<i>obj</i>) and final output (<i>bin</i>) folders are cleaned.</p> <h2>ARGUMENTS</h2>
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
<p><b>--artifacts-path &lt;ARTIFACTS_DIR&gt;</b><b></b></p>
<p>All build output files from the executed command will go in subfolders under the specified path, separated by project. For more information see Artifacts Output Layout. This option and the value provided must be explicitly cascaded in any dotnet command that depends on the output of another dotnet command, for example, when using dotnet build --no-restore and dotnet publish --no-build. Available since .NET 8 SDK.</p>
<p><b>-c|--configuration &lt;CONFIGURATION&gt;</b><b></b></p>
<p>Defines the build configuration. The default for most projects is Debug, but you can override the build configuration settings in your project. This option is only required when cleaning if you specified it during build time.</p>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>The framework that was specified at build time. The framework must be defined in the project file. If you specified the framework at build time, you must specify the framework when cleaning.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--nologo</b><b></b></dd>
</dl> <p>Doesn’t display the startup banner or the copyright message.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>The directory that contains the build artifacts to clean. Specify the -f|--framework &lt;FRAMEWORK&gt; switch with the output directory switch if you specified the framework when the project was built.</p>
<dl> 
<dt>•</dt> 
<dd>.NET 7.0.200 SDK and later</dd>
</dl> <p>If you specify the --output option when running this command on a solution, the CLI will emit a warning (an error in 7.0.200) due to the unclear semantics of the output path. The --output option is disallowed because all outputs of all built projects would be copied into the specified directory, which isn’t compatible with multi-targeted projects, as well as projects that have different versions of direct and transitive dependencies. For more information, see Solution-level --output option no longer valid for build-related commands.</p> <dl> 
<dt>•</dt> 
<dd><b>-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>Cleans the output folder of the specified runtime. This is used when a self-contained deployment was created.</p> <p><b>--tl:[auto|on|off]</b><b></b></p>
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
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is normal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Clean a default build of the project:</dd>
<dd> <pre>dotnet clean
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Clean a file-based program:</dd>
<dd> <pre>dotnet clean Program.cs.
    </pre> </dd></dl>
<p>File-based app support was added in .NET SDK 10.0.100.</p> <dl> 
<dt>•</dt> 
<dd>Clean a project built using the Release configuration:</dd>
<dd> <pre>dotnet clean --configuration Release
    </pre> </dd></dl>
