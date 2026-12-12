---

title: "asciidoc(1)"
name: "asciidoc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asciidoc/"
description: "asciidoc – converts an AsciiDoc text file to HTML or DocBook"
---

<p> asciidoc &#8211; converts an AsciiDoc text file to HTML or DocBook </p>
<h2>SYNOPSIS</h2>
<p> <code>asciidoc</code> [<i>OPTIONS</i>] <i>FILE</i></p>
<h2>DESCRIPTION</h2>
<p> The <a href="/docs/linux/man/1-asciidoc/">asciidoc</a>(1) command translates the AsciiDoc text file <i>FILE</i> to DocBook or HTML. If <i>FILE</i> is <i>&#8211;</i> then the standard input is used.</p>
<h2>OPTIONS</h2>
<p> <code>-a, --attribute</code>=<i>ATTRIBUTE</i></p>
<dl>
<dd> Define or delete document attribute. <i>ATTRIBUTE</i> is formatted like <i>NAME=VALUE</i>. Command-line attributes take precedence over document and configuration file attributes. Alternate acceptable forms are <i>NAME</i> (the <i>VALUE</i> defaults to an empty string); <i>NAME!</i> (delete the <i>NAME</i> attribute); <i>NAME=VALUE@</i> (do not override document or configuration file attributes). Values containing spaces should be enclosed in double-quote characters. This option may be specified more than once. A special attribute named <i>trace</i> controls the output of diagnostic information.</dd></dl>
<p> <code>-b, --backend</code>=<i>BACKEND</i></p>
<dl>
<dd> Backend output file format: <i>docbook45</i>, <i>xhtml11</i>, <i>html4</i>, <i>html5</i>, <i>slidy</i>, <i>wordpress</i> or <i>latex</i> (the <i>latex</i> backend is experimental). You can also use the backend alias names <i>html</i> (aliased to <i>xhtml11</i>) or <i>docbook</i> (aliased to <i>docbook45</i>). Defaults to <i>html</i>. The <code>--backend</code> option is also used to manage backend plugins (see <code>PLUGIN COMMANDS</code>).</dd></dl>
<p> <code>-f, --conf-file</code>=<i>CONF_FILE</i></p>
<dl>
<dd> Use configuration file <i>CONF_FILE</i>.Configuration files processed in command-line order (after implicit configuration files). This option may be specified more than once.</dd></dl>
<p> <code>--doctest</code></p>
<dl>
<dd> Run Python doctests in <i>asciidoc</i> module.</dd></dl>
<p> <code>-d, --doctype</code>=<i>DOCTYPE</i></p>
<dl>
<dd> Document type: <i>article</i>, <i>manpage</i> or <i>book</i>. The <i>book</i> document type is only supported by the <i>docbook</i> backend. Default document type is <i>article</i>.</dd></dl>
<p> <code>-c, --dump-conf</code></p>
<dl>
<dd> Dump configuration to stdout.</dd></dl>
<p> <code>--filter</code>=<i>FILTER</i></p>
<dl>
<dd> Specify the name of a filter to be loaded (used to load filters that are not auto-loaded). This option may be specified more than once. The <code>--filter</code> option is also used to manage filter plugins (see <code>PLUGIN COMMANDS</code>).</dd></dl>
<p> <code>-h, --help</code> [<i>TOPIC</i>]</p>
<dl>
<dd> Print help TOPIC. <code>--help</code> <i>topics</i> will print a list of help topics, <code>--help</code> <i>syntax</i> summarizes AsciiDoc syntax, <code>--help</code> <i>manpage</i> prints the AsciiDoc manpage.</dd></dl>
<p> <code>-e, --no-conf</code></p>
<dl>
<dd> Exclude implicitly loaded configuration files except for those named like the input file (<i>infile.conf</i> and <i>infile-backend.conf</i>).</dd></dl>
<p> <code>-s, --no-header-footer</code></p>
<dl>
<dd> Suppress document header and footer output.</dd></dl>
<p> <code>-o, --out-file</code>=<i>OUT_FILE</i></p>
<dl>
<dd> Write output to file <i>OUT_FILE</i>. Defaults to the base name of input file with <i>backend</i> extension. If the input is stdin then the outfile defaults to stdout. If <i>OUT_FILE</i> is <i>&#8211;</i> then the standard output is used.</dd></dl>
<p> <code>-n, --section-numbers</code></p>
<dl>
<dd> Auto-number HTML article section titles. Synonym for <code>--attribute numbered</code>.</dd></dl>
<p> <code>--safe</code></p>
<dl>
<dd> Enable safe mode. Safe mode is disabled by default. AsciiDoc <i>safe mode</i> skips potentially dangerous scripted sections in AsciiDoc source files.</dd></dl>
<p> <code>--theme</code>=<i>THEME</i></p>
<dl>
<dd> Specify a theme name. Synonym for <code>--attribute theme</code>=<i>THEME</i>. The <code>--theme</code> option is also used to manage theme plugins (see <code>PLUGIN COMMANDS</code>).</dd></dl>
<p> <code>-v, --verbose</code></p>
<dl>
<dd> Verbosely print processing information and configuration file checks to stderr.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Print program version number.</dd></dl>
<h2>PLUGIN COMMANDS</h2>
<p> The <a href="/docs/linux/man/1-asciidoc/">asciidoc</a>(1) <code>--filter</code>, <code>--backend</code> and <code>--theme</code> options are used to install, remove and list AsciiDoc filter, backend and theme plugins. Syntax: </p>
<dl>
<dd>
<pre><code>
asciidoc OPTION install ZIP_FILE[PLUGINS_DIR] asciidoc OPTION remove PLUGIN_NAME[PLUGINS_DIR] asciidoc OPTION list
    asciidoc OPTION build ZIP_FILE PLUGIN_SOURCE
</code></pre>
</dd></dl>
<p> Where: </p>
<p> <code>OPTION</code></p>
<dl>
<dd> <a href="/docs/linux/man/1-asciidoc/">asciidoc</a>(1) <code>--filter</code>, <code>--backend</code> or <code>--theme</code> option specifying the type of plugin.</dd></dl>
<p> <code>PLUGIN_NAME</code></p>
<dl>
<dd> A unique plugin name containing only alphanumeric or underscore characters.</dd></dl>
<p> <code>ZIP_FILE</code></p>
<dl>
<dd> A Zip file containing plugin resources, the name must start with the plugin name e.g. my_filter-1.0.zip packages filter my_filter.</dd></dl>
<p> <code>PLUGINS_DIR</code></p>
<dl>
<dd> The directory containing installed plugins. Each plugin is contained in its own separate subdirectory which has the same name as the plugin. <code>PLUGINS_DIR</code> defaults to the $HOME/.asciidoc/filters (for filter plugins) or $HOME/.asciidoc/backends (for backend plugins) or $HOME/.asciidoc/themes (for theme plugins).</dd></dl>
<p> <code>PLUGIN_SOURCE</code></p>
<dl>
<dd> The name of a directory containing the plugin source files or the name of a single source file.</dd></dl>
<p> The plugin commands perform as follows: </p>
<p> <code>install</code></p>
<dl>
<dd> Create a subdirectory in <code>PLUGINS_DIR</code> with the same name as the plugin then extract the <code>ZIP_FILE</code> into it.</dd></dl>
<p> <code>remove</code></p>
<dl>
<dd> Delete the <code>PLUGIN_NAME</code> plugin subdirectory and all its contents from the <code>PLUGINS_DIR</code>.</dd></dl>
<p> <code>list</code></p>
<dl>
<dd> List the names and locations of all installed filter or theme plugins (including standard plugins installed in the global configuration directory).</dd></dl>
<p> <code>build</code></p>
<dl>
<dd> Create a plugin file named <code>ZIP_FILE</code> containing the files and subdirectories specified by <code>PLUGIN_SOURCE</code>. File and directory names starting with a period are skipped.</dd></dl>
<h2>EXIT STATUS</h2>
<p> <code>0</code></p>
<dl>
<dd> Success</dd></dl>
<p> <code>1</code></p>
<dl>
<dd> Failure (syntax or usage error; configuration error; document processing failure; unexpected error).</dd></dl>
<h2>BUGS</h2>
<p> See the AsciiDoc distribution BUGS file.</p>
<h2>AUTHOR</h2>
<p> AsciiDoc was originally written by Stuart Rackham. Many people have contributed to it.</p>
<h2>RESOURCES</h2>
<p> SourceForge: <a rel="nofollow" href="http://sourceforge.net/projects/asciidoc/">http://sourceforge.net/projects/asciidoc/</a> </p>
<p> Main web site: <a rel="nofollow" href="http://www.methods.co.nz/asciidoc/">http://www.methods.co.nz/asciidoc/</a></p>
<h2>COPYING</h2>
<p> Copyright (C) 2002-2011 Stuart Rackham. Free use of this software is granted under the terms of the GNU General Public License (GPL). </p>
