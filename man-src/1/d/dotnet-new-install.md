---
title: "dotnet-new-install(1)"
name: "dotnet-new-install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new-install/"
description: "dotnet-new-install – installs a template package."
---

<h2>dotnet new install</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-new-install - installs a template package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new install &lt;PATH|NUGET_ID&gt;  [--interactive] [--add-source|--nuget-source &lt;SOURCE&gt;] [--force]
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new install command installs a template package from the PATH or NUGET_ID provided. If you want to install a specific version or prerelease version of a template package, specify the version in the format &lt;package-name&gt;@&lt;package-version&gt;. (The colon separator :: was deprecated in favor of the @ character in .NET 9.0.200 SDK.) By default, dotnet new passes * for the version, which represents the latest stable package version. For more information, see the Examples section.</p>
<p>If a version of the template package was already installed when you run this command, the template package will be updated to the specified version. If no version is specified, the package is updated to the latest stable version. Starting with .NET SDK 6.0.100, if the argument specifies the version, and that version of the NuGet package is already installed, it won’t be reinstalled. If the argument is a PATH and it’s already installed, it won’t be reinstalled.</p>
<p>Prior to .NET SDK 6.0.100, template packages were managed individually for each .NET SDK version, including patch versions. For example, if you install the template package using dotnet new --install in .NET SDK 5.0.100, it will be installed only for .NET SDK 5.0.100. Templates from the package won’t be available in other .NET SDK versions installed on your machine.</p>
<p>Starting with .NET SDK 6.0.100, installed template packages are available in later .NET SDK versions installed on your machine. A template package installed in .NET SDK 6.0.100 will also be available in .NET SDK 6.0.101, .NET SDK 6.0.200, and so on. However, these template packages won’t be available in .NET SDK versions prior to .NET SDK 6.0.100. To use a template package installed in .NET SDK 6.0.100 or later in earlier .NET SDK versions, you need to install it using dotnet new install in that .NET SDK version.</p>

<p>Starting with the .NET 7 SDK, the dotnet new syntax has changed:</p>
<dl> 
<dt>•</dt> 
<dd>The --list, --search, --install, and --uninstall options became list, search, install, and uninstall subcommands.</dd> 
<dt>•</dt> 
<dd>The --update-apply option became the update subcommand.</dd> 
<dt>•</dt> 
<dd>To use --update-check, use the update subcommand with the --check-only option.</dd>
</dl>
<p>Other options that were available before are still available to use with their respective subcommands. Separate help for each subcommand is available via the -h or --help option: dotnet new &lt;subcommand&gt; --help lists all supported options for the subcommand.</p>
<p>Additionally, tab completion is now available for dotnet new. It supports completion for installed template names and for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion. &gt; &gt; Examples of old syntax: &gt; &gt; - Install the latest version of Azure web jobs project template package: &gt; &gt; dotnetcli &gt; dotnet new --install Microsoft.Azure.WebJobs.ProjectTemplates &gt;</p> <p>[!WARNING] Templates can run MSBuild code and other arbitrary code when triggered. Don’t install or run untrusted .NET templates.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>&lt;PATH|NUGET_ID&gt;</b><b></b></dd>
</dl> <p>The folder on the file system or the NuGet package identifier to install the template package from. dotnet new attempts to install the NuGet package from the NuGet sources available for the current working directory and the sources specified via the --add-source option. If you want to install a specific version or prerelease version of a template package from NuGet source, specify the version in the format &lt;package-name&gt;@&lt;package-version&gt;. (The colon separator :: was deprecated in favor of the @ character in .NET 9.0.200 SDK.)</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--add-source|--nuget-source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>By default, dotnet new install uses the hierarchy of NuGet configuration files from the current directory to determine the NuGet sources for the operation. Specify --nuget-source to use a source in addition to the configured sources. To check the configured sources for the current directory, use dotnet nuget list source. For more information, see Common NuGet Configurations.</p> <p>Following NuGet’s Https Everywhere (https://devblogs.microsoft.com/nuget/https-everywhere/) initiative, dotnet new is phasing out http feeds. If an http feed is passed, it isn’t queried for packages and a warning is displayed. The --force option can be used to override this behavior if necessary.</p> <dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output. Available since .NET SDK 7.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Allows installing template packages from the specified sources even if they would override a template package from another source. Available since .NET SDK 7.0.100.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Install the latest version of SPA templates for ASP.NET Core:</dd>
<dd> <pre>dotnet new install Microsoft.DotNet.Web.Spa.ProjectTemplates
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Install version 2.0 of the SPA templates for ASP.NET Core:</dd>
<dd> <pre>dotnet new install Microsoft.DotNet.Web.Spa.ProjectTemplates@2.0.0
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Install version 2.0 of the SPA templates for ASP.NET Core from a custom NuGet source using interactive mode:</dd>
<dd> <pre>dotnet new install Microsoft.DotNet.Web.Spa.ProjectTemplates@2.0.0 --add-source &quot;https://api.my-custom-nuget.com/v3/index.json&quot; --interactive
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new command</dd> 
<dt>•</dt> 
<dd>dotnet new search command</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd>
</dl>
