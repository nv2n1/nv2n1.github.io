---
title: "dotnet-publish(1)"
name: "dotnet-publish"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-publish/"
description: "dotnet-publish – Publishes the application and its dependencies to a folder for deployment to a hosting system."
---

<h2>dotnet publish</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-publish - Publishes the application and its dependencies to a folder for deployment to a hosting system.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet publish [&lt;PROJECT&gt;|&lt;SOLUTION&gt;|&lt;FILE&gt;] [-a|--arch &lt;ARCHITECTURE&gt;]
    [--artifacts-path &lt;ARTIFACTS_DIR&gt;]
    [-c|--configuration &lt;CONFIGURATION&gt;] [--disable-build-servers]
    [-f|--framework &lt;FRAMEWORK&gt;] [--force] [--interactive]
    [--manifest &lt;PATH_TO_MANIFEST_FILE&gt;] [--no-build] [--no-dependencies]
    [--no-restore] [--nologo] [-o|--output &lt;OUTPUT_DIRECTORY&gt;]
    [--os &lt;OS&gt;] [-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;]
    [-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;]
    [--sc|--self-contained] [--no-self-contained]
    [-s|--source &lt;SOURCE&gt;] [--tl:[auto|on|off]]
    [--ucr|--use-current-runtime]
    [-v|--verbosity &lt;LEVEL&gt;] [--version-suffix &lt;VERSION_SUFFIX&gt;]
dotnet publish -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>dotnet publish compiles the application, reads through its dependencies specified in the project file, and publishes the resulting set of files to a directory. The output includes the following assets:</p>
<dl> 
<dt>•</dt> 
<dd>Intermediate Language (IL) code in an assembly with a <i>dll</i> extension.</dd> 
<dt>•</dt> 
<dd>A <i>.deps.json</i> file that includes all of the dependencies of the project.</dd> 
<dt>•</dt> 
<dd>A <i>.runtimeconfig.json</i> file that specifies the shared runtime that the application expects, as well as other configuration options for the runtime (for example, garbage collection type).</dd> 
<dt>•</dt> 
<dd>The application’s dependencies, which are copied from the NuGet cache into the output folder.</dd>
</dl>
<p>The dotnet publish command’s output is ready for deployment to a hosting system (for example, a server, PC, Mac, laptop) for execution. It’s the only officially supported way to prepare the application for deployment. Depending on the type of deployment that the project specifies, the hosting system may or may not have the .NET shared runtime installed on it. For more information, see .NET application publishing overview.</p> <h3>Implicit restore</h3>
<p>You don’t have to run dotnet restore because it’s run implicitly by all commands that require a restore to occur, such as dotnet new, dotnet build, dotnet run, dotnet test, dotnet publish, and dotnet pack. To disable implicit restore, use the --no-restore option.</p>
<p>The dotnet restore command is still useful in certain scenarios where explicitly restoring makes sense, such as continuous integration builds in Azure DevOps Services or in build systems that need to explicitly control when the restore occurs.</p>
<p>For information about how to manage NuGet feeds, see the dotnet restore documentation.</p> <h3>MSBuild</h3>
<p>The dotnet publish command calls MSBuild, which invokes the Publish target. If the IsPublishable property is set to false for a particular project, the Publish target can’t be invoked, and the dotnet publish command only runs the implicit dotnet restore on the project.</p>
<p>Any parameters passed to dotnet publish are passed to MSBuild. The -c and -o parameters map to MSBuild’s Configuration and PublishDir properties, respectively.</p>
<p>The dotnet publish command accepts MSBuild options, such as -p for setting properties and -l to define a logger. For example, you can set an MSBuild property by using the format: -p:&lt;NAME&gt;=&lt;VALUE&gt;.</p> <h3>.pubxml files</h3>
<p>You can also set publish-related properties by referring to a <i>.pubxml</i> file. For example:</p>
<dl> 
 
<dd> <pre>dotnet publish -p:PublishProfile=FolderProfile
    </pre> </dd>
</dl>
<p>The preceding example uses the <i>FolderProfile.pubxml</i> file that is found in the <i>&lt;project_folder&gt;/Properties/PublishProfiles</i> folder. If you specify a path and file extension when setting the PublishProfile property, they’re ignored. MSBuild by default looks in the <i>Properties/PublishProfiles</i> folder and assumes the <i>pubxml</i> file extension. To specify the path and filename including extension, set the PublishProfileFullPath property instead of the PublishProfile property.</p>
<p>In the <i>.pubxml</i> file:</p>
<dl> 
<dt>•</dt> 
<dd>PublishUrl is used by Visual Studio to denote the Publish target.</dd> 
<dt>•</dt> 
<dd>PublishDir is used by the CLI to denote the Publish target.</dd>
</dl>
<p>If you want the scenario to work in all places, you can initialize both these properties to the same value in the <i>.pubxml</i> file. When GitHub issue dotnet/sdk#20931 (https://github.com/dotnet/sdk/issues/20931) is resolved, only one of these properties will need to be set.</p>
<p>Some properties in the <i>.pubxml</i> file are honored only by Visual Studio and have no effect on dotnet publish. We’re working to bring the CLI more into alignment with Visual Studio’s behavior. But some properties will never be used by the CLI. The CLI and Visual Studio both do the packaging aspect of publishing, and dotnet/sdk#29817 (https://github.com/dotnet/sdk/pull/29817) plans to add support for more properties related to that. But the CLI doesn’t do the deployment automation aspect of publishing, and properties related to that aren’t supported. The most notable <i>.pubxml</i> properties that aren’t supported by dotnet publish are the following ones that impact the build:</p>
<dl> 
<dt>•</dt> 
<dd>LastUsedBuildConfiguration</dd> 
<dt>•</dt> 
<dd>Configuration</dd> 
<dt>•</dt> 
<dd>Platform</dd> 
<dt>•</dt> 
<dd>LastUsedPlatform</dd> 
<dt>•</dt> 
<dd>TargetFramework</dd> 
<dt>•</dt> 
<dd>TargetFrameworks</dd> 
<dt>•</dt> 
<dd>RuntimeIdentifier</dd> 
<dt>•</dt> 
<dd>RuntimeIdentifiers</dd>
</dl> <h3>MSBuild properties</h3>
<p>The following MSBuild properties change the output of dotnet publish.</p>
<dl> 
<dt>•</dt> 
<dd>PublishReadyToRun</dd>
</dl> <p>Compiles application assemblies as ReadyToRun (R2R) format. R2R is a form of ahead-of-time (AOT) compilation. For more information, see ReadyToRun images.</p>
<p>To see warnings about missing dependencies that could cause runtime failures, use PublishReadyToRunShowWarnings=true.</p>
<p>We recommend that you specify PublishReadyToRun in a publish profile rather than on the command line.</p> <dl> 
<dt>•</dt> 
<dd>PublishSingleFile</dd>
</dl> <p>Packages the app into a platform-specific single-file executable. For more information about single-file publishing, see the single-file bundler design document (https://github.com/dotnet/designs/blob/main/accepted/2020/single-file/design.md). When this property is set to true, the PublishSelfContained property is implicitly set to true.</p>
<p>We recommend that you specify this option in the project file rather than on the command line.</p> <dl> 
<dt>•</dt> 
<dd>PublishTrimmed</dd>
</dl> <p>Trims unused libraries to reduce the deployment size of an app when publishing a self-contained executable. For more information, see Trim self-contained deployments and executables. Available since .NET 6 SDK.</p>
<p>We recommend that you specify this option in the project file rather than on the command line.</p> <p>For more information, see the following resources:</p>
<dl> 
<dt>•</dt> 
<dd>MSBuild command-line reference</dd> 
<dt>•</dt> 
<dd>Visual Studio publish profiles (.pubxml) for ASP.NET Core app deployment</dd> 
<dt>•</dt> 
<dd>dotnet msbuild</dd>
</dl> <h3>Workload manifest downloads</h3>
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
<p><b>-c|--configuration &lt;CONFIGURATION&gt;</b><b></b></p>
<p>Defines the build configuration. If you’re developing with the .NET 8 SDK or a later version, the command uses the Release configuration by default for projects whose TargetFramework is set to net8.0 or a later version. The default build configuration is Debug for earlier versions of the SDK and for earlier target frameworks. You can override the default in project settings or by using this option. For more information, see `dotnet publish' uses Release configuration and `dotnet pack' uses Release configuration.</p>
<p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Publishes the application for the specified target framework. You must specify the target framework in the project file.</p> <dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Forces all dependencies to be resolved even if the last restore was successful. Specifying this flag is the same as deleting the <i>project.assets.json</i> file.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--manifest &lt;PATH_TO_MANIFEST_FILE&gt;</b><b></b></dd>
</dl> <p>Specifies one or several target manifests to use to trim the set of packages published with the app. The manifest file is part of the output of the dotnet store command. To specify multiple manifests, add a --manifest option for each manifest.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-build</b><b></b></dd>
</dl> <p>Doesn’t build the project before publishing. It also implicitly sets the --no-restore flag.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-dependencies</b><b></b></dd>
</dl> <p>Ignores project-to-project references and only restores the root project.</p> <dl> 
<dt>•</dt> 
<dd><b>--nologo</b><b></b></dd>
</dl> <p>Doesn’t display the startup banner or the copyright message.</p> <dl> 
<dt>•</dt> 
<dd><b>--no-restore</b><b></b></dd>
</dl> <p>Doesn’t execute an implicit restore when running the command.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Specifies the path for the output directory.</p>
<p>If not specified, it defaults to <i>[project_file_folder]/bin/[configuration]/[framework]/publish/</i> for a framework-dependent executable and cross-platform binaries. It defaults to <i>[project_file_folder]/bin/[configuration]/[framework]/[runtime]/publish/</i> for a self-contained executable.</p>
<p>In a web project, if the output folder is in the project folder, successive dotnet publish commands result in nested output folders. For example, if the project folder is <i>myproject</i>, and the publish output folder is <i>myproject/publish</i>, and you run dotnet publish twice, the second run puts content files such as <i>.config</i> and <i>.json</i> files in <i>myproject/publish/publish</i>. To avoid nesting publish folders, specify a publish folder that isn’t <b>directly</b> under the project folder, or exclude the publish folder from the project. To exclude a publish folder named <i>publishoutput</i>, add the following element to a PropertyGroup element in the <i>.csproj</i> file:</p>
<dl> 
 
<dd> <pre>&lt;DefaultItemExcludes&gt;$(DefaultItemExcludes);publishoutput**&lt;/DefaultItemExcludes&gt;
    </pre> </dd> 
<dt>•</dt> 
<dd>.NET 7.0.200 SDK and later</dd>
</dl> <p>If you specify the --output option when running this command on a solution, the CLI will emit a warning (an error in 7.0.200) due to the unclear semantics of the output path. The --output option is disallowed because all outputs of all built projects would be copied into the specified directory, which isn’t compatible with multi-targeted projects, as well as projects that have different versions of direct and transitive dependencies. For more information, see Solution-level --output option no longer valid for build-related commands.</p> <dl> 
<dt>•</dt> 
<dd>.NET Core 3.x SDK and later</dd>
</dl> <p>If you specify a relative path when publishing a project, the generated output directory is relative to the current working directory, not to the project file location.</p>
<p>If you specify a relative path when publishing a solution, all output for all projects goes into the specified folder relative to the current working directory. To make publish output go to separate folders for each project, specify a relative path by using the msbuild PublishDir property instead of the --output option. For example, dotnet publish -p:PublishDir=.\publish sends publish output for each project to a publish folder under the folder that contains the project file.</p> <p><b>--os &lt;OS&gt;</b><b></b></p>
<p>Specifies the target operating system (OS). This is a shorthand syntax for setting the Runtime Identifier (RID), where the provided value is combined with the default RID. For example, on a win-x64 machine, specifying --os linux sets the RID to linux-x64. If you use this option, don’t use the -r|--runtime option. Available since .NET 6.</p>
<p><b>--sc|--self-contained</b><b></b></p>
<p>Publish the .NET runtime with your application so the runtime doesn’t need to be installed on the target machine.</p>
<dl> 
<dt>•</dt> 
<dd><b>-p|--property:&lt;PROPERTYNAME&gt;=&lt;VALUE&gt;</b><b></b></dd>
</dl> <p>Sets one or more MSBuild properties. Specify multiple properties delimited by semicolons or by repeating the option:</p>
<dl> 
 
<dd> <pre>--property:&lt;NAME1&gt;=&lt;VALUE1&gt;;&lt;NAME2&gt;=&lt;VALUE2&gt;
--property:&lt;NAME1&gt;=&lt;VALUE1&gt; --property:&lt;NAME2&gt;=&lt;VALUE2&gt;
    </pre> </dd>
</dl> <p><b>--no-self-contained</b><b></b></p>
<p>Publish your application as a framework-dependent application. A compatible .NET runtime must be installed on the target machine to run your application.</p>
<dl> 
<dt>•</dt> 
<dd><b>--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>The URI of the NuGet package source to use during the restore operation.</p> <dl> 
<dt>•</dt> 
<dd><b>-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>Publishes the application for a given runtime. For a list of Runtime Identifiers (RIDs), see the RID catalog. For more information, see .NET application publishing overview. If you use this option, use --self-contained or --no-self-contained also.</p> <p>Publishing can be done on the <i>solution</i> level and on the single <i>project</i> level. When publishing from the <i>solution</i> level by specifying the optional &lt;SOLUTION&gt; parameter or leaving it default, MSBuild first compiles the output into the publish directory <b>without</b> any symbols. This means that later compilations done by MSBuild, based on the initial compilation, will still not include any details for specified &lt;RUNTIME_IDENTIFIER&gt;.</p>
<p>This is expected behavior. To avoid this behavior either publish for a single project by specifying the optional &lt;PROJECT&gt; parameter for your RID or specify RIDs directly in the project config by adding the &lt;RuntimeIdentifiers&gt; property.</p> <p><b>--tl:[auto|on|off]</b><b></b></p>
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
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>--version-suffix &lt;VERSION_SUFFIX&gt;</b><b></b></dd>
</dl> <p>Defines the version suffix to replace the asterisk (*) in the version field of the project file.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Create a framework-dependent cross-platform binary for the project in the current directory:</dd>
<dd> <pre>dotnet publish
    </pre> </dd></dl>
<p>Starting with .NET Core 3.0 SDK, this example also creates a framework-dependent executable for the current platform.</p> <dl> 
<dt>•</dt> 
<dd>Create a self-contained executable for the project in the current directory, for a specific runtime:</dd>
<dd> <pre>dotnet publish --runtime osx-x64
    </pre> </dd></dl>
<p>The RID must be in the project file.</p> <dl> 
<dt>•</dt> 
<dd>Create a framework-dependent executable for the project in the current directory, for a specific platform:</dd>
<dd> <pre>dotnet publish --runtime osx-x64 --self-contained false
    </pre> </dd></dl>
<p>The RID must be in the project file. This example applies to .NET Core 3.0 SDK and later versions.</p> <dl> 
<dt>•</dt> 
<dd>Publish the project in the current directory, for a specific runtime and target framework:</dd>
<dd> <pre>dotnet publish --framework net8.0 --runtime osx-x64
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Publish the specified project file:</dd>
<dd> <pre>dotnet publish ~/projects/app1/app1.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Publish the current application but don’t restore project-to-project (P2P) references, just the root project during the restore operation:</dd>
<dd> <pre>dotnet publish --no-dependencies
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Publish the file-based C# program <i>app.cs</i> in the current directory:</dd>
<dd> <pre>dotnet publish app.cs
    </pre> </dd></dl>
<p>File-based program support was added in .NET SDK 10.0.100.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>.NET application publishing overview</dd> 
<dt>•</dt> 
<dd>Target frameworks</dd> 
<dt>•</dt> 
<dd>Runtime Identifier (RID) catalog</dd> 
<dt>•</dt> 
<dd>Containerize a .NET app with dotnet publish</dd> 
<dt>•</dt> 
<dd>Working with macOS Catalina Notarization</dd> 
<dt>•</dt> 
<dd>Directory structure of a published application</dd> 
<dt>•</dt> 
<dd>MSBuild command-line reference</dd> 
<dt>•</dt> 
<dd>Visual Studio publish profiles (.pubxml) for ASP.NET Core app deployment</dd> 
<dt>•</dt> 
<dd>dotnet msbuild</dd> 
<dt>•</dt> 
<dd>Trim self-contained deployments</dd>
</dl>
