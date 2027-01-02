---
title: "dotnet-restore(1)"
name: "dotnet-restore"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-restore/"
description: "dotnet-restore – Restores the dependencies and tools of a project."
---

<h2>dotnet restore</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-restore - Restores the dependencies and tools of a project.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet restore [&lt;PROJECT&gt;|&lt;SOLUTION&gt;|&lt;FILE&gt;]
  [-a|--arch &lt;ARCHITECTURE&gt;] [--artifacts-path &lt;ARTIFACTS_DIR&gt;] [--configfile &lt;FILE&gt;]
  [--disable-build-servers] [--disable-parallel] [-f|--force] [--force-evaluate]
  [--ignore-failed-sources] [--interactive] [--lock-file-path &lt;LOCK_FILE_PATH&gt;]
  [--locked-mode] [--no-dependencies] [--no-http-cache]
  [--os &lt;OS&gt;] [--packages &lt;PACKAGES_DIRECTORY&gt;]
  [-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;] [-s|--source &lt;SOURCE&gt;]
  [--tl:[auto|on|off]] [--ucr|--use-current-runtime] [--use-lock-file]
  [-v|--verbosity &lt;LEVEL&gt;]
dotnet restore -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A .NET project typically references external libraries in NuGet (https://www.nuget.org) packages that provide additional functionality. These external dependencies are referenced in the project file (<i>.csproj</i> or <i>.vbproj</i>). When you run the dotnet restore command, the .NET CLI uses NuGet to look for these dependencies and download them if necessary. It also ensures that all the dependencies required by the project are compatible with each other and that there are no conflicts between them. Once the command is completed, all the dependencies required by the project are available in a local cache and can be used by the .NET CLI to build and run the application.</p>
<p>In most cases, you don’t need to explicitly use the dotnet restore command, since if a NuGet restore is necessary, the following commands run it implicitly:</p>
<dl> 
<dt>•</dt> 
<dd>dotnet new</dd> 
<dt>•</dt> 
<dd>dotnet build</dd> 
<dt>•</dt> 
<dd>dotnet build-server</dd> 
<dt>•</dt> 
<dd>dotnet run</dd> 
<dt>•</dt> 
<dd>dotnet test</dd> 
<dt>•</dt> 
<dd>dotnet publish</dd> 
<dt>•</dt> 
<dd>dotnet pack</dd>
</dl>
<p>Sometimes, it might be inconvenient to run the implicit NuGet restore with these commands. For example, some automated systems, such as build systems, need to call dotnet restore explicitly to control when the restore occurs so that they can control network usage. To prevent the implicit NuGet restore, you can use the --no-restore flag with any of these commands.</p> <p>Signed package verification during restore operations requires a certificate root store that is valid for both code signing and timestamping. For more information, see NuGet signed package verification.</p> <h3>Specify feeds</h3>
<p>To restore the dependencies, NuGet needs the feeds where the packages are located. Feeds are usually provided via the <i>nuget.config</i> configuration file. A default configuration file is provided when the .NET SDK is installed. To specify additional feeds, do one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>Create your own <i>nuget.config</i> file in the project directory. For more information, see Common NuGet configurations and nuget.config differences later in this article.</dd> 
<dt>•</dt> 
<dd>Use dotnet nuget commands such as dotnet nuget add source.</dd>
</dl>
<p>You can override the <i>nuget.config</i> feeds with the -s option.</p>
<p>For information about how to use authenticated feeds, see Consuming packages from authenticated feeds.</p> <h3>Global packages folder</h3>
<p>For dependencies, you can specify where the restored packages are placed during the restore operation using the --packages argument. If not specified, the default NuGet package cache is used, which is found in the .nuget/packages directory in the user’s home directory on all operating systems. For example, <i>/home/user1</i> on Linux or <i>C:</i> on Windows.</p> <h3>Project-specific tooling</h3>
<p>For project-specific tooling, dotnet restore first restores the package in which the tool is packed, and then proceeds to restore the tool’s dependencies as specified in its project file.</p> <h3>nuget.config differences</h3>
<p>The behavior of the dotnet restore command is affected by the settings in the <i>nuget.config</i> file, if present. For example, setting the globalPackagesFolder in <i>nuget.config</i> places the restored NuGet packages in the specified folder. This is an alternative to specifying the --packages option on the dotnet restore command. For more information, see the nuget.config reference.</p>
<p>There are three specific settings that dotnet restore ignores:</p>
<dl> 
<dt>•</dt> 
<dd>bindingRedirects</dd>
</dl> <p>Binding redirects don’t work with &lt;PackageReference&gt; elements and .NET only supports &lt;PackageReference&gt; elements for NuGet packages.</p> <dl> 
<dt>•</dt> 
<dd>solution</dd>
</dl> <p>This setting is Visual Studio specific and doesn’t apply to .NET. .NET doesn’t use a packages.config file and instead uses &lt;PackageReference&gt; elements for NuGet packages.</p> <dl> 
<dt>•</dt> 
<dd>trustedSigners</dd>
</dl> <p>Support for cross-platform package signature verification was added in the .NET 5.0.100 SDK.</p> <h3>Workload manifest downloads</h3>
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
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>--disable-parallel</b><b></b></dd>
</dl> <p>Disables restoring multiple projects in parallel.</p> <dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Forces all dependencies to be resolved even if the last restore was successful. Specifying this flag is the same as deleting the <i>project.assets.json</i> file.</p> <dl> 
<dt>•</dt> 
<dd><b>--force-evaluate</b><b></b></dd>
</dl> <p>Forces restore to reevaluate all dependencies even if a lock file already exists.</p> <dl> 
<dt>•</dt> 
<dd><b>--ignore-failed-sources</b><b></b></dd>
</dl> <p>Only warn about failed sources if there are packages meeting the version requirement.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--lock-file-path &lt;LOCK_FILE_PATH&gt;</b><b></b></dd>
</dl> <p>Output location where project lock file is written. By default, this is <i>PROJECT_ROOT.lock.json</i>.</p> <dl> 
<dt>•</dt> 
<dd><b>--locked-mode</b><b></b></dd>
</dl> <p>Don’t allow updating project lock file.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-dependencies</b><b></b></dd>
</dl> <p>When restoring a project with project-to-project (P2P) references, restores the root project and not the references.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-http-cache</b><b></b></dd>
</dl> <p>Disable HTTP caching for packages.</p> <dl> 
<dt>•</dt> 
<dd><b>--os</b><b></b></dd>
</dl> <p>Specifies the target operating system (OS). This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --os linux sets the RID to linux-x64.</p>
<p>Introduced in .NET SDK 10.0.100</p> <dl> 
<dt>•</dt> 
<dd><b>--packages &lt;PACKAGES_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Specifies the directory for restored packages.</p> <dl> 
<dt>•</dt> 
<dd><b>-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>Specifies a runtime for the package restore. This is used to restore packages for runtimes not explicitly listed in the &lt;RuntimeIdentifiers&gt; tag in the <i>.csproj</i> file. For a list of Runtime Identifiers (RIDs), see the RID catalog.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>Specifies the URI of the NuGet package source to use during the restore operation. This setting overrides all of the sources specified in the <i>nuget.config</i> files. Multiple sources can be provided by specifying this option multiple times.</p> <p><b>--ucr|--use-current-runtime</b><b></b></p>
<p>Use the current runtime as the target runtime.</p>
<dl> 
<dt>•</dt> 
<dd><b>--use-lock-file</b><b></b></dd>
</dl> <p>Enables project lock file to be generated and used with restore.</p> <p><b>--tl:[auto|on|off]</b><b></b></p>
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
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Restore dependencies and tools for the project in the current directory:</dd>
<dd> <pre>dotnet restore
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Restore dependencies and tools for the app1 project found in the given path:</dd>
<dd> <pre>dotnet restore ./projects/app1/app1.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Restore the dependencies and tools for the project in the current directory using the file path provided as the source:</dd>
<dd> <pre>dotnet restore -s c:\packages\mypackages
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Restore the dependencies and tools for the project in the current directory using the two file paths provided as sources:</dd>
<dd> <pre>dotnet restore -s c:\packages\mypackages -s c:\packages\myotherpackages
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Restore dependencies and tools for the project in the current directory showing detailed output:</dd>
<dd> <pre>dotnet restore --verbosity detailed
    </pre> </dd></dl> <h3>Audit for security vulnerabilities</h3>
<p>Starting in .NET 8, dotnet restore includes NuGet security auditing. This auditing produces a report of security vulnerabilities with the affected package name, the severity of the vulnerability, and a link to the advisory for more details.</p>
<p>To opt out of the security auditing, set the &lt;NuGetAudit&gt; MSBuild property to false in your project file.</p>
<p>To get vulnerability data, starting in .NET 9, you can use auditSources in addition to packageSources. If no audit sources are provided, dotnet restore uses package sources instead. NuGet audits any source as long as the source provides the VulnerabilityInfo resource.</p>
<p>To list NuGet.org as an audit source, define the following in the <i>nuget.config</i> file:</p>
<dl> 
 
<dd> <pre>&lt;configuration&gt;
    &lt;auditSources&gt;
        &lt;clear /&gt;
        &lt;add key=&quot;nuget.org&quot; value=&quot;https://api.nuget.org/v3/index.json&quot; /&gt;
    &lt;/auditSources&gt;
&lt;/configuration&gt;
    </pre> </dd>
</dl>
<p>You can configure the level at which auditing will fail by setting the &lt;NuGetAuditLevel&gt; MSBuild property. Possible values are low, moderate, high, and critical. For example if you only want to see moderate, high, and critical advisories, you can set the property to moderate.</p>
<p>In .NET 8 and .NET 9, only <i>direct</i> package references are audited by default. Starting in .NET 10, NuGet audits both <i>direct</i> and <i>transitive</i> package references by default. You can change the mode by setting the &lt;NuGetAuditMode&gt; MSBuild property to direct or all.</p>
<p>For more information, see Auditing package dependencies for security vulnerabilities.</p>
