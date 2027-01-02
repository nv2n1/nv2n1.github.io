---
title: "dotnet-new-search(1)"
name: "dotnet-new-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-new-search/"
description: "dotnet-new-search – searches for the templates supported by dotnet-new on NuGet.org."
---

<h2>dotnet new search</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-new-search - searches for the templates supported by dotnet-new on NuGet.org.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet new search &lt;TEMPLATE_NAME&gt;
dotnet new search [&lt;TEMPLATE_NAME&gt;] [--author &lt;AUTHOR&gt;] [-lang|--language &lt;language&gt;]
    [--package &lt;PACKAGE&gt;] [--tag &lt;TAG&gt;] [--type &lt;TYPE&gt;]
    [--columns &lt;author|language|tags|type&gt;] [--columns-all]
    [-d|--diagnostics] [--verbosity &lt;LEVEL&gt;] [-h|--help]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet new search command searches for templates supported by dotnet new on NuGet.org. When the is specified, searches for templates containing the specified name.</p>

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
<p>Additionally, tab completion is now available for dotnet new. It supports completion for installed template names and for the options a selected template provides. To activate tab completion for the .NET SDK, see Enable tab completion. &gt; &gt; Examples of the old syntax: &gt; &gt; - Search for all templates available on NuGet.org matching the “we” substring and supporting the F# language &gt; &gt; dotnetcli &gt; dotnet new we --search --language &quot;F#&quot; &gt;</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>TEMPLATE_NAME</b><b></b></dd>
</dl> <p>If the argument is specified, only templates containing &lt;TEMPLATE_NAME&gt; in the template name or short name will be shown. The argument is mandatory when --author, --language, --package, --tag, or --type options are not specified.</p> <p>Starting with .NET SDK 6.0.100, you can put the &lt;TEMPLATE_NAME&gt; argument after the --search option. For example, dotnet new --search web provides the same result as dotnet new web --search. Using more than one argument is not allowed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--author &lt;AUTHOR&gt;</b><b></b></dd>
</dl> <p>Filters templates based on template author. A partial match is supported.</p> <dl> 
<dt>•</dt> 
<dd><b>--columns &lt;COLUMNS&gt;</b><b></b></dd>
</dl> <p>The list of columns to display in the output. The supported columns are:</p>
<dl> 
<dt>•</dt> 
<dd>author - The template author.</dd> 
<dt>•</dt> 
<dd>language - The template language.</dd> 
<dt>•</dt> 
<dd>tags - The list of template tags.</dd> 
<dt>•</dt> 
<dd>type - The template type.</dd>
</dl>
<p>The template name, short name, package name, an indication if it’s a trusted source, and total downloads count are always shown. The default list of columns is template name, short name, language, package, an indication if it’s a trusted source, and total downloads. To specify multiple columns, use the --columns option multiple times.</p> <dl> 
<dt>•</dt> 
<dd><b>--columns-all</b><b></b></dd>
</dl> <p>Displays all columns in the output.</p> <dl> 
<dt>•</dt> 
<dd><b>-d|--diagnostics</b><b></b></dd>
</dl> <p>Enables diagnostic output. Available since .NET SDK 7.0.100.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>-lang|--language &lt;language&gt;</b><b></b></dd>
</dl> <p>Filters templates based on language supported by the template. The language accepted varies by the template, possible languages are C#, F#, VB, SQL, JSON, TypeScript, and more. Not valid for some templates.</p> <p>Some shells interpret # as a special character. In those cases, enclose the language parameter value in quotes. For example, dotnet new --search --language &quot;F#&quot;.</p> <dl> 
<dt>•</dt> 
<dd><b>--package &lt;PACKAGE&gt;</b><b></b></dd>
</dl> <p>Filters templates based on NuGet package ID. A partial match is supported.</p> <dl> 
<dt>•</dt> 
<dd><b>--tag &lt;TAG&gt;</b><b></b></dd>
</dl> <p>Filters templates based on template tags. To be selected, a template must have at least one tag that exactly matches the criteria.</p> <dl> 
<dt>•</dt> 
<dd><b>--type &lt;TYPE&gt;</b><b></b></dd>
</dl> <p>Filters templates based on template type. Predefined values are project, item, and solution.</p> <dl> 
<dt>•</dt> 
<dd><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></dd>
</dl> <p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], and diag[nostic]. Available since .NET SDK 7.0.100.</p> <p>To ensure that the template package appears in dotnet new --search result, set the NuGet package type to Template.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Search for all templates available on NuGet.org matching the <i>spa</i> substring.</dd>
<dd> <pre>dotnet new search spa
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search for all templates available on NuGet.org matching the <i>we</i> substring and supporting the F# language.</dd>
<dd> <pre>dotnet new search we --language &quot;F#&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search for item templates.</dd>
<dd> <pre>dotnet new search --type item
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search for all C# templates, showing the type and tags in the output.</dd>
<dd> <pre>dotnet new search --language &quot;C#&quot; --columns &quot;type&quot; --columns &quot;tags&quot;
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>dotnet new command</dd> 
<dt>•</dt> 
<dd>dotnet new list command</dd> 
<dt>•</dt> 
<dd>.NET templates for authors</dd>
</dl>
