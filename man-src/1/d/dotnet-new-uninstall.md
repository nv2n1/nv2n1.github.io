---
title: "dotnet-new-uninstall(1)"
name: "dotnet-new-uninstall"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new-uninstall/"
description: "dotnet-new-uninstall – uninstalls a template package."
---

<h2>dotnet new uninstall</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-new-uninstall - uninstalls a template package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new uninstall &lt;PATH|NUGET_ID&gt; 
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new uninstall command uninstalls a template package at the PATH or NUGET_ID provided. When the &lt;PATH|NUGET_ID&gt; value isn’t specified, all currently installed template packages and their associated templates are displayed. When specifying NUGET_ID, don’t include the version number.</p>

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
<p>Additionally, tab completion is now available for dotnet new. It supports completion for installed template names and for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion. &gt; &gt; Examples of the old syntax: &gt; &gt; - List the installed templates and details about them, including how to uninstall them: &gt; &gt; dotnetcli &gt; dotnet new --uninstall &gt; &gt; &gt; - Uninstall the Azure web jobs project template package: &gt; &gt; dotnetcli &gt; dotnet new --uninstall Microsoft.Azure.WebJobs.ProjectTemplates &gt;</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>&lt;PATH|NUGET_ID&gt;</b><b></b></dd>
</dl> <p>The folder on the file system or the NuGet package identifier the package was installed from. Note that the version for the NuGet package should not be specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output. Available since .NET SDK 7.0.100.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List the installed templates and details about them, including how to uninstall them:</dd>
<dd> <pre>dotnet new uninstall
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Uninstall the SPA templates for ASP.NET Core:</dd>
<dd> <pre>dotnet new uninstall Microsoft.DotNet.Web.Spa.ProjectTemplates
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new command</dd> 
<dt>•</dt> 
<dd>dotnet new list command</dd> 
<dt>•</dt> 
<dd>dotnet new search command</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd>
</dl>
