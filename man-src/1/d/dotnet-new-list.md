---
title: "dotnet-new-list(1)"
name: "dotnet-new-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new-list/"
description: "dotnet-new-list – Lists available templates to be run using dotnet-new."
---

<h2>dotnet new list</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-new-list - Lists available templates to be run using dotnet-new.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new list [&lt;TEMPLATE_NAME&gt;] [--author &lt;AUTHOR&gt;] [-lang|--language {&quot;C#&quot;|&quot;F#&quot;|VB}]
    [--tag &lt;TAG&gt;] [--type &lt;TYPE&gt;] [--columns &lt;COLUMNS&gt;] [--columns-all]
    [-o|--output &lt;output&gt;] [--project &lt;project&gt;] [--ignore-constraints]
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new list command lists available templates to use with dotnet new. If the is specified, lists templates containing the specified name. This option lists only default and installed templates. To find templates in NuGet that you can install locally, use the search command.</p>
<p>Starting with .NET SDK 7.0.100, the list command might not show all the templates installed on the machine. It takes the result of template constraints into account, and the templates that can’t be used won’t be shown. To force show all the templates, use the --ignore-constraints option.</p>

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
<p>Additionally, tab completion is now available for dotnet new. It supports completion for installed template names and for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion. &gt; &gt; Examples of the old syntax: &gt; &gt; - List all Single Page Application (SPA) templates: &gt; - since .NET SDK 6.0.100 &gt; &gt; dotnetcli &gt; dotnet new --list spa &gt; &gt; &gt; - before .NET SDK 6.0.100 &gt; &gt; dotnetcli &gt; dotnet new spa --list &gt;</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>TEMPLATE_NAME</b><b></b></dd>
</dl> <p>If the argument is specified, only the templates containing &lt;TEMPLATE_NAME&gt; in template name or short name will be shown.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--author &lt;AUTHOR&gt;</b><b></b></dd>
</dl> <p>Filters templates based on template author. Partial match is supported. Available since .NET SDK 5.0.300.</p> <dl> 
<dt>•</dt> 
<dd><b>--columns &lt;COLUMNS&gt;</b><b></b></dd>
</dl> <p>Comma-separated list of columns to display in the output. The supported columns are:</p>
<dl> 
<dt>•</dt> 
<dd>language - A comma-separated list of languages supported by the template.</dd> 
<dt>•</dt> 
<dd>tags - The list of template tags.</dd> 
<dt>•</dt> 
<dd>author - The template author.</dd> 
<dt>•</dt> 
<dd>type - The template type: project or item.</dd>
</dl>
<p>The template name and short name are always shown. The default list of columns is template name, short name, language, and tags. This list is equivalent to specifying --columns=language,tags. Available since .NET SDK 5.0.300.</p> <dl> 
<dt>•</dt> 
<dd><b>--columns-all</b><b></b></dd>
</dl> <p>Displays all columns in the output. Available since .NET SDK 5.0.300.</p> <dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output. Available since .NET SDK 7.0.100.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--ignore-constraints</b><b></b></dd>
</dl> <p>Disables checking if the template meets the constraints to be run. Available since .NET SDK 7.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>-lang|--language {C#|F#|VB}</b><b></b></dd>
</dl> <p>Filters templates based on language supported by the template. The language accepted varies by the template. Not valid for some templates.</p> <p>Some shells interpret # as a special character. In those cases, enclose the language parameter value in quotes. For example, dotnet new --list --language &quot;F#&quot;.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Location to place the generated output. The default is the current directory. For the list command, it might be necessary to specify the output directory to correctly evaluate constraints for the template. Available since .NET SDK 7.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>--project &lt;PROJECT_PATH&gt;</b><b></b></dd>
</dl> <p>The project that the template is added to. For the list command, it might be needed to specify the project the template is being added to to correctly evaluate constraints for the template. Available since .NET SDK 7.0.100.</p> <dl> 
<dt>•</dt> 
<dd><b>--tag &lt;TAG&gt;</b><b></b></dd>
</dl> <p>Filters templates based on template tags. To be selected, a template must have at least one tag that exactly matches the criteria. Available since .NET SDK 5.0.300.</p> <dl> 
<dt>•</dt> 
<dd><b>--type &lt;TYPE&gt;</b><b></b></dd>
</dl> <p>Filters templates based on template type. Predefined values are project, item, and solution.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List all templates</dd>
<dd> <pre>dotnet new list
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List all Single Page Application (SPA) templates:</dd>
<dd> <pre>dotnet new list spa
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List all templates matching the <i>we</i> substring.</dd>
<dd> <pre>dotnet new list we
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List all templates matching the <i>we</i> substring that support the F# language.</dd>
<dd> <pre>dotnet new list we --language &quot;F#&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List all item templates.</dd>
<dd> <pre>dotnet new list --type item
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List all C# templates, showing the author and the type in the output.</dd>
<dd> <pre>dotnet new list --language &quot;C#&quot; --columns &quot;author,type&quot;
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new command</dd> 
<dt>•</dt> 
<dd>dotnet new search command</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd>
</dl>
