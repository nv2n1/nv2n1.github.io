---
title: "dotnet-new(1)"
name: "dotnet-new"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new/"
description: "dotnet-new – Creates a new project, configuration file, or solution based on the specified template."
---

<h2>dotnet new &lt;TEMPLATE&gt;</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-new - Creates a new project, configuration file, or solution based on the specified template.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new &lt;TEMPLATE&gt; [--dry-run] [--force] [-lang|--language {&quot;C#&quot;|&quot;F#&quot;|VB}]
    [-n|--name &lt;OUTPUT_NAME&gt;] [-f|--framework &lt;FRAMEWORK&gt;] [--no-update-check]
    [-o|--output &lt;OUTPUT_DIRECTORY&gt;] [--project &lt;PROJECT_PATH&gt;]
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [Template options]
dotnet new -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new command creates a .NET project or other artifacts based on a template.</p>
<p>The command calls the template engine (https://github.com/dotnet/templating) to create the artifacts on disk based on the specified template and options.</p>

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
<p>Additionally, tab completion is now available for dotnet new. It supports completion for installed template names and for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion.</p> <h3>Tab completion</h3>
<p>Starting with .NET SDK 7.0.100, tab completion is available for dotnet new. It supports completion for installed template names, as well as completion for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion.</p> <h3>Implicit restore</h3>
<p>You don’t have to run dotnet restore because it’s run implicitly by all commands that require a restore to occur, such as dotnet new, dotnet build, dotnet run, dotnet test, dotnet publish, and dotnet pack. To disable implicit restore, use the --no-restore option.</p>
<p>The dotnet restore command is still useful in certain scenarios where explicitly restoring makes sense, such as continuous integration builds in Azure DevOps Services or in build systems that need to explicitly control when the restore occurs.</p>
<p>For information about how to manage NuGet feeds, see the dotnet restore documentation.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>TEMPLATE</b><b></b></dd>
</dl> <p>The template to instantiate when the command is invoked. Each template might have specific options you can pass. For more information, see Template options.</p>
<p>You can run dotnet new list to see a list of all installed templates.</p>
<p>The search command should be used to search for templates in NuGet.org.</p>
<p>For a list of templates that ship with the .NET SDK, see Preinstalled templates.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--dry-run</b><b></b></dd>
</dl> <p>Displays a summary of what would happen if the given command were run if it would result in a template creation.</p> <dl> 
<dt>•</dt> 
<dd><b>--force</b><b></b></dd>
</dl> <p>Forces content to be generated even if it would change existing files. This is required when the template chosen would override existing files in the output directory.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>-lang|--language {C#|F#|VB}</b><b></b></dd>
</dl> <p>The language of the template to create. The language accepted varies by the template (see defaults in the arguments section). Not valid for some templates.</p> <p>Some shells interpret # as a special character. In those cases, enclose the language parameter value in quotes. For example, dotnet new console -lang &quot;F#&quot;.</p> <dl> 
<dt>•</dt> 
<dd><b>-n|--name &lt;OUTPUT_NAME&gt;</b><b></b></dd>
</dl> <p>The name for the created output. If no name is specified, the name of the current directory is used.</p> <dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Specifies the target framework. It expects a target framework moniker (TFM). Examples: “net6.0”, “net7.0-macos”. This value will be reflected in the project file.</p> <dl> 
<dt>•</dt> 
<dd><b>-no-update-check</b><b></b></dd>
</dl> <p>Disables checking for template package updates when instantiating a template. Available since .NET SDK 6.0.100. When instantiating the template from a template package that was installed by using dotnet new --install, dotnet new checks if there is an update for the template. Starting with .NET 6, no update checks are done for .NET default templates. To update .NET default templates, install the patch version of the .NET SDK.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Location to place the generated output. The default is the current directory.</p> <dl> 
<dt>•</dt> 
<dd><b>--project &lt;PROJECT_PATH&gt;</b><b></b></dd>
</dl> <p>The project that the template is added to. This project is used for context evaluation. If not specified, the project in the current or parent directories will be used. Available since .NET SDK 7.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output. Available since .NET SDK 7.0.100.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>Template options</h3>
<p>Each template may have additional options defined. For more information, see .NET default templates for dotnet new.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Create a C# console application project:</dd>
<dd> <pre>dotnet new console
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Create an F# console application project in the current directory:</dd>
<dd> <pre>dotnet new console --language &quot;F#&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Create a .NET Standard 2.0 class library project in the specified directory:</dd>
<dd> <pre>dotnet new classlib --framework &quot;netstandard2.0&quot; -o MyLibrary
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Create a new ASP.NET Core C# MVC project in the current directory with no authentication:</dd>
<dd> <pre>dotnet new mvc -au None
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Create a new xUnit project:</dd>
<dd> <pre>dotnet new xunit
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Create a <i>global.json</i> in the current directory setting the SDK version to 8.0.101:</dd>
<dd> <pre>dotnet new globaljson --sdk-version 8.0.101 --roll-forward latestFeature
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Show help for the C# console application template:</dd>
<dd> <pre>dotnet new console -h
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Show help for the F# console application template:</dd>
<dd> <pre>dotnet new console --language &quot;F#&quot; -h
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new list command</dd> 
<dt>•</dt> 
<dd>dotnet new search command</dd> 
<dt>•</dt> 
<dd>dotnet new install command</dd> 
<dt>•</dt> 
<dd>.NET default templates for dotnet new</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd> 
<dt>•</dt> 
<dd>Create a custom template for dotnet new</dd>
</dl>
