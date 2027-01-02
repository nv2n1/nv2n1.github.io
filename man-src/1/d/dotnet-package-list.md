---
title: "dotnet-package-list(1)"
name: "dotnet-package-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-package-list/"
description: "dotnet-package-list – Lists the package references for a project or solution."
---

<h2>dotnet package list</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-package-list - Lists the package references for a project or solution.</p> <p>If you’re using .NET 9 SDK or earlier, use the “verb first” form (dotnet-list-package) instead. The “noun first” form was introduced in .NET 10. For more information, see More consistent command order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet package list [--config &lt;SOURCE&gt;]
    [--deprecated] [--project [&lt;PROJECT&gt;|&lt;SOLUTION&gt;]]
    [-f|--framework &lt;FRAMEWORK&gt;] [--highest-minor] [--highest-patch]
    [--include-prerelease] [--include-transitive] [--interactive]
    [--no-restore] [--outdated] [--source &lt;SOURCE&gt;] [-v|--verbosity &lt;LEVEL&gt;]
    [--vulnerable]
    [--format &lt;console|json&gt;]
    [--output-version &lt;VERSION&gt;]
dotnet package list -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet package list command provides a convenient option to list all NuGet package references for a specific project or a solution. Starting with <b>.NET 10</b>, the command automatically performs restore if necessary before generating the results. In earlier versions, you first need to <b>build/restore the project</b> in order to have the assets needed for this command to process. The following example shows the output of the dotnet package list command for the SentimentAnalysis (https://github.com/dotnet/samples/tree/main/machine-learning/tutorials/SentimentAnalysis) project:</p>
<dl> 
 
<dd> <pre>Restore complete (5.9s)
Build succeeded in 6.0s
Project 'SentimentAnalysis' has the following package references
   [netcoreapp2.1]:
   Top-level Package               Requested   Resolved
   &gt; Microsoft.ML                  1.4.0       1.4.0
   &gt; Microsoft.NETCore.App   (A)   [2.1.0, )   2.1.0
(A) : Auto-referenced package.
    </pre> </dd>
</dl>
<p>The <b>Requested</b> column refers to the package version specified in the project file and can be a range. The <b>Resolved</b> column lists the version that the project is currently using and is always a single value. The packages displaying an (A) right next to their names represent implicit package references that are inferred from your project settings (Sdk type, or &lt;TargetFramework&gt; or &lt;TargetFrameworks&gt; property).</p>
<p>If you want to skip the automatic restore, you can use the --no-restore option. Example dotnet package list --no-restore:</p>
<dl> 
 
<dd> <pre>Project 'SentimentAnalysis' has the following package references
   [netcoreapp2.1]:
   Top-level Package               Requested   Resolved
   &gt; Microsoft.ML                  1.4.0       1.4.0
   &gt; Microsoft.NETCore.App   (A)   [2.1.0, )   2.1.0
(A) : Auto-referenced package.
    </pre> </dd>
</dl>
<p>Use the --outdated option to find out if there are newer versions available of the packages you’re using in your projects. By default, --outdated lists the latest stable packages unless the resolved version is also a prerelease version. To include prerelease versions when listing newer versions, also specify the --include-prerelease option. To update a package to the latest version, use dotnet package add.</p>
<p>The following example shows the output of the dotnet package list --outdated --include-prerelease command for the same project as the previous example:</p>
<dl> 
 
<dd> <pre>Restore complete (0.6s)
Build succeeded in 0.7s
The following sources were used:
   https://api.nuget.org/v3/index.json
   C:\Program Files (x86)\Microsoft SDKs\NuGetPackages\
Project `SentimentAnalysis` has the following updates to its packages
   [netcoreapp2.1]:
   Top-level Package      Requested   Resolved   Latest
   &gt; Microsoft.ML         1.4.0       1.4.0      1.5.0-preview
    </pre> </dd>
</dl>
<p>If you need to find out whether your project has transitive dependencies, use the --include-transitive option. Transitive dependencies occur when you add a package to your project that in turn relies on another package. The following example shows the output from running the dotnet package list --include-transitive command for the HelloPlugin (https://github.com/dotnet/samples/tree/main/core/extensions/AppWithPlugin/HelloPlugin) project, which displays top-level packages and the packages they depend on:</p>
<dl> 
 
<dd> <pre>Restore complete (0.6s)
Build succeeded in 0.7s
Project 'HelloPlugin' has the following package references
   [netcoreapp3.0]:
   Transitive Package      Resolved
   &gt; PluginBase            1.0.0
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<p>PROJECT | SOLUTION</p>
<p>The project or solution file to operate on. If not specified, the command searches the current directory for one. If more than one solution or project is found, an error is thrown.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--config &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>The NuGet sources to use when searching for newer packages. Requires the --outdated option.</p> <dl> 
<dt>•</dt> 
<dd><b>--deprecated</b><b></b></dd>
</dl> <p>Displays packages that have been deprecated.</p> <dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Displays only the packages applicable for the specified target framework. To specify multiple frameworks, repeat the option multiple times. For example: --framework net6.0 --framework netstandard2.0. The short form of the option (-f) is available starting in .NET 9 SDK.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--highest-minor</b><b></b></dd>
</dl> <p>Considers only the packages with a matching major version number when searching for newer packages. Requires the --outdated or --deprecated option.</p> <dl> 
<dt>•</dt> 
<dd><b>--highest-patch</b><b></b></dd>
</dl> <p>Considers only the packages with a matching major and minor version numbers when searching for newer packages. Requires the --outdated or --deprecated option.</p> <dl> 
<dt>•</dt> 
<dd><b>--include-prerelease</b><b></b></dd>
</dl> <p>Considers packages with prerelease versions when searching for newer packages. Requires the --outdated or --deprecated option.</p> <dl> 
<dt>•</dt> 
<dd><b>--include-transitive</b><b></b></dd>
</dl> <p>Lists transitive packages, in addition to the top-level packages. When specifying this option, you get a list of packages that the top-level packages depend on.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--no-restore</b><b></b></dd>
</dl> <p>Don’t restore before running the command.</p> <dl> 
<dt>•</dt> 
<dd><b>--outdated</b><b></b></dd>
</dl> <p>Lists packages that have newer versions available.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>The NuGet sources to use when searching for newer packages. Requires the --outdated or --deprecated option.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>--vulnerable</b><b></b></dd>
</dl> <p>Lists packages that have known vulnerabilities. Cannot be combined with --deprecated or --outdated options. Available starting in <b>.NET SDK 9.0.300</b>, this option uses the &lt;AuditSources&gt; property in your configuration file to specify your source of vulnerability data, which is acquired from the VulnerabilityInfo resource. If &lt;AuditSources&gt; is not specified, the specified &lt;PackageSources&gt; are used to load vulnerability data. For more information, see Audit sources and How to scan NuGet packages for security vulnerabilities (https://devblogs.microsoft.com/nuget/how-to-scan-nuget-packages-for-security-vulnerabilities/).</p> <dl> 
<dt>•</dt> 
<dd><b>--format &lt;console|json&gt;</b><b></b></dd>
</dl> <p>Sets the report output format. Allowed values are console, json. Defaults to console. Available starting in .NET SDK 7.0.200.</p> <dl> 
<dt>•</dt> 
<dd><b>--output-version &lt;VERSION&gt;</b><b></b></dd>
</dl> <p>Sets the report output version. Allowed value is 1. Defaults to 1. Requires the --format json option. When a new JSON version is available, the command will produce the new format by default. This option will let you specify that the command should produce an earlier format. Available starting in .NET SDK 7.0.200.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List package references of a specific project:</dd>
<dd> <pre>dotnet package list --project SentimentAnalysis.csproj
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List package references that have newer versions available, including prerelease versions:</dd>
<dd> <pre>dotnet package list --outdated --include-prerelease
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List package references for a specific target framework:</dd>
<dd> <pre>dotnet package list --framework netcoreapp3.0
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List package references in machine readable json output format:</dd>
<dd> <pre>dotnet package list --format json
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List package references for a specific target framework in machine readable json output format:</dd>
<dd> <pre> dotnet package list --framework netcoreapp3.0 --format json
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Save machine readable json output of package references, including transitive dependency and vulnerability details into a file:</dd>
<dd> <pre>dotnet package list --include-transitive --vulnerable --format json &gt;&gt; dependencyReport.json
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List package references in machine readable json output format with output version 1:</dd>
<dd> <pre>dotnet package list --format json --output-version 1
    </pre> </dd></dl>
