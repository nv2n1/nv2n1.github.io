---
title: "yardoc(1)"
name: "yardoc"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yardoc/"
description: "yardoc – Ruby tool to generate documentation for the Ruby programming language"
---

<p>yardoc – Ruby tool to generate documentation for the Ruby programming language</p> <h2>SYNOPSIS</h2>
<pre><code>yarddoc [options] [source_files [- extra_files]] yard doc [options] [source_files [- extra_files]]</code></pre><h2>DESCRIPTION</h2>
<p><b>yard</b>(1) is an extensible documentation generation tool for the Ruby programming language. It enables the user to generate consistent, usable documentation that can be exported to a number of formats very easily, and also supports extending for custom Ruby constructs such as custom class level definitions.</p>
<p><b>yardoc</b>, synonym for <b>yard</b> <b>doc</b> generates the documentation from the list of <i>source_files</i>. If this list is omitted, &quot;{lib,app}/**/*.rb ext/**/*.c&quot; is used.</p>
<p>A base set of options can be specified by adding a <b>.yardopts</b> file to your base path containing all extra options separated by whitespace.</p> <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-b</b>, <b>--db</b> <i>FILE</i></dt> 
<dd>Use a specified .yardoc db to load from or save to (defaults to .yardoc)</dd> 
<dt><b>--</b>[<b>no-</b>]<b>single-db</b></dt> 
<dd>Whether code objects should be stored to single database file (advanced)</dd> 
<dt><b>-n</b>, <b>--no-output</b></dt> 
<dd>Only generate .yardoc database, no documentation.</dd> 
<dt><b>-c</b>, <b>--use-cache</b> [<i>FILE</i>]</dt> 
<dd>Use the cached .yardoc db to generate documentation (defaults to no cache)</dd> 
<dt><b>--no-cache</b></dt> 
<dd>Clear .yardoc db before parsing source.</dd> 
<dt><b>--</b>[<b>no-</b>]<b>yardopts</b> [<i>FILE</i>]</dt> 
<dd>If arguments should be read from FILE (defaults to yes, FILE defaults to .yardopts)</dd> 
<dt><b>--</b>[<b>no-</b>]<b>document</b></dt> 
<dd>If arguments should be read from .document file (defaults to yes)</dd> 
<dt><b>--no-save</b></dt> 
<dd>Do not save the parsed data to the yardoc db</dd> 
<dt><b>--exclude</b> <i>REGEXP</i></dt> 
<dd>Ignores a file if it matches path match (regexp)</dd>
</dl> <h3>Output options</h3>
<dl> 
<dt><b>--one-file</b></dt> 
<dd>Generates output as a single file</dd> 
<dt><b>--list</b></dt> 
<dd>List objects to standard out (implies <b>-n</b>)</dd> 
<dt><b>--no-public</b></dt> 
<dd>Don't show public methods. (default shows public)</dd> 
<dt><b>--protected</b></dt> 
<dd>Show protected methods. (default hides protected)</dd> 
<dt><b>--private</b></dt> 
<dd>Show private methods. (default hides private)</dd> 
<dt><b>--no-private</b></dt> 
<dd>Hide objects with @private tag</dd> 
<dt><b>--[no-]api API</b></dt> 
<dd>Generates documentation for a given API (objects which define the correct @api tag). If <b>--no-api</b> is given, displays objects with no @api tag.</dd> 
<dt><b>--embed-mixins</b></dt> 
<dd>Embeds mixin methods into class documentation</dd> 
<dt><b>--embed-mixin [MODULE]</b></dt> 
<dd>Embeds mixin methods from a particular module into class documentation</dd> 
<dt><b>--no-highlight</b></dt> 
<dd>Don't highlight code blocks in output.</dd> 
<dt><b>--default-return TYPE</b></dt> 
<dd>Shown if method has no return type. (defaults to 'Object')</dd> 
<dt><b>--hide-void-return</b></dt> 
<dd>Hides return types specified as 'void'. (default is shown)</dd> 
<dt><b>--query QUERY</b></dt> 
<dd>Only show objects that match a specific query</dd> 
<dt><b>--title TITLE</b></dt> 
<dd>Add a specific title to HTML documents</dd> 
<dt><b>-r</b>, <b>--readme</b>, <b>--main</b> <i>FILE</i></dt> 
<dd>The readme file used as the title page of documentation.</dd> 
<dt><b>--files</b> <i>FILE1</i>,<i>FILE2</i>,...</dt> 
<dd>Any extra comma separated static files to be included (eg. FAQ)</dd> 
<dt><b>--asset</b> <i>FROM</i>[:<i>TO</i>]</dt> 
<dd>A file or directory to copy over to output directory after generating</dd> 
<dt><b>-o</b>, <b>--output-dir</b> <i>PATH</i></dt> 
<dd>The output directory. (defaults to ./doc)</dd> 
<dt><b>-m</b>, <b>--markup</b> <b>MARKUP</b></dt> 
<dd>Markup style used in documentation, like textile, markdown or rdoc (defaults to rdoc).</dd> 
<dt><b>-M</b> <i>MARKUP_PROVIDER</i></dt> 
<dd>Overrides the library used to process markup</dd> 
<dt><b>--markup-provider</b></dt> 
<dd>formatting (specify the gem name)</dd> 
<dt><b>--charset</b> <i>ENC</i></dt> 
<dd>Character set to use when parsing files (default is system locale)</dd> 
<dt><b>-t</b>, <b>--template</b> <i>TEMPLATE</i></dt> 
<dd>The template to use. (defaults to &quot;default&quot;)</dd> 
<dt><b>-p</b>, <b>--template-path</b> <i>PATH</i></dt> 
<dd>The template path to look for templates in. (used with -t).</dd> 
<dt><b>-f</b>, <b>--format</b> <i>FORMAT</i></dt> 
<dd>The output format for the template (defaults to html).</dd> 
<dt><b>--no-stats</b></dt> 
<dd>Don't print statistics</dd> 
<dt><b>--locale</b> <i>LOCALE</i></dt> 
<dd>The locale for generated documentation (defaults to en).</dd> 
<dt><b>--po-dir</b> <i>DIR</i></dt> 
<dd>The directory that has .po files (defaults to #{YARD::Registry.po_dir}).</dd>
</dl> <h3>Tag options:</h3>
<p>(<i>TAG</i>:<i>TITLE</i> looks like: '<b>overload</b>:<b>Overloaded Method</b>')</p>
<dl> 
<dt><b>--tag</b> <i>TAG</i>:<i>TITLE</i></dt> 
<dd>Registers a new free-form metadata @tag</dd> 
<dt><b>--type-tag</b> <i>TAG</i>:<i>TITLE</i></dt> 
<dd>Tag with an optional types field</dd> 
<dt><b>--type-name-tag</b> <i>TAG</i>:<i>TITLE</i></dt> 
<dd>Tag with optional types and a name field</dd> 
<dt><b>--name-tag</b> <i>TAG</i>:<i>TITLE</i></dt> 
<dd>Tag with a name field</dd> 
<dt><b>--title-tag</b> <i>TAG</i>:<i>TITLE</i></dt> 
<dd>Tag with first line as title field</dd> 
<dt><b>--hide-tag</b> <i>TAG</i></dt> 
<dd>Hides a previously defined tag from templates</dd> 
<dt><b>--transitive-tag</b> <i>TAG</i></dt> 
<dd>Marks a tag as transitive</dd> 
<dt><b>--non-transitive-tag</b> <i>TAG</i></dt> 
<dd>Marks a tag as not transitive</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-e</b>, <b>--load</b> <i>FILE</i></dt> 
<dd>A Ruby script to load before running command.</dd> 
<dt><b>--plugin</b> <i>PLUGIN</i></dt> 
<dd>Load a YARD plugin (gem with `yard-' prefix)</dd> 
<dt><b>--legacy</b></dt> 
<dd>Use old style Ruby parser and handlers. Always on in 1.8.x.</dd> 
<dt><b>--safe</b></dt> 
<dd>Enable safe mode for this instance</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Show no warnings.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show more information.</dd> 
<dt><b>--debug</b></dt> 
<dd>Show debugging information.</dd> 
<dt><b>--backtrace</b></dt> 
<dd>Show stack traces</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>yardoc</b> <b>-o</b> &quot;documentation/&quot; - &quot;FAQ&quot; &quot;LICENSE&quot;</p>
<p>The above example outputs documentation for files in &quot;lib/**/*.rb&quot; to &quot;documentation/&quot; including the extra files &quot;FAQ&quot; and &quot;LICENSE&quot;.</p> <h2>SEE ALSO</h2>
<p><b>yard</b>(1).</p> <h2>AUTHORS</h2>
<p><b>yard</b> has been developed by Loren Segal &lt;lsegal@soen.ca&gt;.</p>
<p>This manual page has been written for the Debian Project by Cédric Boutillier (but may used by others).</p>
