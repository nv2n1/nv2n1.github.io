---
title: "dotnet-new-update(1)"
name: "dotnet-new-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new-update/"
description: "dotnet-new-update – updates installed template packages."
---

<h2>dotnet new update</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-new-update - updates installed template packages.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new update [--interactive] [--add-source|--nuget-source &lt;SOURCE&gt;]
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [-h|--help]
dotnet new update --check-only|--dry-run [--interactive] [--add-source|--nuget-source &lt;SOURCE&gt;]
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new update command updates installed template packages. The dotnet new update command with --check-only option checks for available updates for installed template packages without applying them.</p>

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
<p>Additionally, tab completion is now available for dotnet new. It supports completion for installed template names and for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion. &gt; &gt; Examples of the old syntax: &gt; &gt; - Show help for the update subcommand. &gt; &gt; - Check for updates for installed template packages: &gt; &gt; dotnetcli &gt; dotnet new --update-check &gt; &gt; &gt; - Update installed template packages: &gt; &gt; dotnetcli &gt; dotnet new --update-apply &gt;</p> <h2>OPTIONS</h2>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--add-source|--nuget-source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>By default, dotnet new update uses the hierarchy of NuGet configuration files from the current directory to determine the NuGet sources for the operation. Specify --nuget-source to use a source in addition to the configured sources. To check the configured sources for the current directory, use dotnet nuget list source. For more information, see Common NuGet Configurations. Available since .NET SDK 7.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>--check-only|--dry-run</b><b></b></dd>
</dl>
<p>Only checks for updates and displays the template packages to be updated, without applying any updates.</p>
<dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output. Available since .NET SDK 7.0.100.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Updates the installed template packages using NuGet configuration for the current directory:</dd>
<dd> <pre>dotnet new update 
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Updates the installed template packages also checking a custom NuGet source using interactive mode:</dd>
<dd> <pre>dotnet new update --add-source &quot;https://api.my-custom-nuget.com/v3/index.json&quot; --interactive
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new command</dd> 
<dt>•</dt> 
<dd>dotnet new search command</dd> 
<dt>•</dt> 
<dd>dotnet new install command</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd>
</dl>
