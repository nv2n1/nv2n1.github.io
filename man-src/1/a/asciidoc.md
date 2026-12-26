---

title: "asciidoc(1)"
name: "asciidoc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asciidoc/"
description: "asciidoc – converts an AsciiDoc text file to HTML or DocBook"
---

<p>asciidoc – converts an AsciiDoc text file to HTML or DocBook</p> <h2>SYNOPSIS</h2>
<pre><code>asciidoc [OPTIONS] FILE</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-asciidoc/">asciidoc</a>(1) command translates the AsciiDoc text file <i>FILE</i> to DocBook or HTML. If <i>FILE</i> is <i>-</i> then the standard input is used.</p> <h2>OPTIONS</h2>
<p><b>-a, --attribute</b>=<i>ATTRIBUTE</i></p>
<p>Define or delete document attribute. <i>ATTRIBUTE</i> is formatted like <i>NAME=VALUE</i>. Command-line attributes take precedence over document and configuration file attributes. Alternate acceptable forms are <i>NAME</i> (the <i>VALUE</i> defaults to an empty string); <i>NAME!</i> (delete the <i>NAME</i> attribute); <i>NAME=VALUE@</i> (do not override document or configuration file attributes). Values containing spaces should be enclosed in double-quote characters. This option may be specified more than once. A special attribute named <i>trace</i> controls the output of diagnostic information.</p>
<p><b>-b, --backend</b>=<i>BACKEND</i></p>
<p>Backend output file format: <i>docbook45</i>, <i>docbook5</i>, <i>xhtml11</i>, <i>html4</i>, <i>html5</i>, <i>slidy</i>, <i>wordpress</i> or <i>latex</i> (the <i>latex</i> backend is experimental). You can also use the backend alias names <i>html</i> (aliased to <i>xhtml11</i>) or <i>docbook</i> (aliased to <i>docbook45</i>). Defaults to <i>html</i>. The <b>--backend</b> option is also used to manage backend plugins (see <b>PLUGIN COMMANDS</b>).</p>
<p><b>-f, --conf-file</b>=<i>CONF_FILE</i></p>
<p>Use configuration file <i>CONF_FILE</i>.Configuration files processed in command-line order (after implicit configuration files). This option may be specified more than once.</p>
<p><b>--doctest</b></p>
<p>Run Python doctests in <i>asciidoc</i> module.</p>
<p><b>-d, --doctype</b>=<i>DOCTYPE</i></p>
<p>Document type: <i>article</i>, <i>manpage</i> or <i>book</i>. The <i>book</i> document type is only supported by the <i>docbook</i> backends. Default document type is <i>article</i>.</p>
<p><b>-c, --dump-conf</b></p>
<p>Dump configuration to stdout.</p>
<p><b>--filter</b>=<i>FILTER</i></p>
<p>Specify the name of a filter to be loaded (used to load filters that are not auto-loaded). This option may be specified more than once. The <b>--filter</b> option is also used to manage filter plugins (see <b>PLUGIN COMMANDS</b>).</p>
<p><b>-h, --help</b> [<i>TOPIC</i>]</p>
<p>Print help TOPIC. <b>--help</b> <i>topics</i> will print a list of help topics, <b>--help</b> <i>syntax</i> summarizes AsciiDoc syntax, <b>--help</b> <i>manpage</i> prints the AsciiDoc manpage.</p>
<p><b>-e, --no-conf</b></p>
<p>Exclude implicitly loaded configuration files except for those named like the input file (<i>infile.conf</i> and <i>infile-backend.conf</i>).</p>
<p><b>-s, --no-header-footer</b></p>
<p>Suppress document header and footer output.</p>
<p><b>-o, --out-file</b>=<i>OUT_FILE</i></p>
<p>Write output to file <i>OUT_FILE</i>. Defaults to the base name of input file with <i>backend</i> extension. If the input is stdin then the outfile defaults to stdout. If <i>OUT_FILE</i> is <i>-</i> then the standard output is used.</p>
<p><b>-n, --section-numbers</b></p>
<p>Auto-number HTML article section titles. Synonym for <b>--attribute numbered</b>.</p>
<p><b>--safe</b></p>
<p>Enable safe mode. Safe mode is disabled by default. AsciiDoc <i>safe mode</i> skips potentially dangerous scripted sections in AsciiDoc source files.</p>
<p><b>--theme</b>=<i>THEME</i></p>
<p>Specify a theme name. Synonym for <b>--attribute theme</b>=<i>THEME</i>. The <b>--theme</b> option is also used to manage theme plugins (see <b>PLUGIN COMMANDS</b>).</p>
<p><b>-v, --verbose</b></p>
<p>Verbosely print processing information and configuration file checks to stderr.</p>
<p><b>--version</b></p>
<p>Print program version number.</p> <h2>PLUGIN COMMANDS</h2>
<p>The <a href="/docs/linux/man/1-asciidoc/">asciidoc</a>(1) <b>--filter</b>, <b>--backend</b> and <b>--theme</b> options are used to install, remove and list AsciiDoc filter, backend and theme plugins. Syntax:</p>
 <pre>asciidoc OPTION install ZIP_FILE [PLUGINS_DIR]
asciidoc OPTION remove PLUGIN_NAME [PLUGINS_DIR]
asciidoc OPTION list
asciidoc OPTION build ZIP_FILE PLUGIN_SOURCE</pre> <p>Where:</p>
<p><b>OPTION</b></p>
<p><a href="/docs/linux/man/1-asciidoc/">asciidoc</a>(1) <b>--filter</b>, <b>--backend</b> or <b>--theme</b> option specifying the type of plugin.</p>
<p><b>PLUGIN_NAME</b></p>
<p>A unique plugin name containing only alphanumeric or underscore characters.</p>
<p><b>ZIP_FILE</b></p>
<p>A Zip file containing plugin resources, the name must start with the plugin name e.g. my_filter-1.0.zip packages filter my_filter.</p>
<p><b>PLUGINS_DIR</b></p>
<p>The directory containing installed plugins. Each plugin is contained in its own separate subdirectory which has the same name as the plugin. <b>PLUGINS_DIR</b> defaults to the $HOME/.asciidoc/filters (for filter plugins) or $HOME/.asciidoc/backends (for backend plugins) or $HOME/.asciidoc/themes (for theme plugins).</p>
<p><b>PLUGIN_SOURCE</b></p>
<p>The name of a directory containing the plugin source files or the name of a single source file.</p>
<p>The plugin commands perform as follows:</p>
<p><b>install</b></p>
<p>Create a subdirectory in <b>PLUGINS_DIR</b> with the same name as the plugin then extract the <b>ZIP_FILE</b> into it.</p>
<p><b>remove</b></p>
<p>Delete the <b>PLUGIN_NAME</b> plugin subdirectory and all its contents from the <b>PLUGINS_DIR</b>.</p>
<p><b>list</b></p>
<p>List the names and locations of all installed filter or theme plugins (including standard plugins installed in the global configuration directory).</p>
<p><b>build</b></p>
<p>Create a plugin file named <b>ZIP_FILE</b> containing the files and subdirectories specified by <b>PLUGIN_SOURCE</b>. File and directory names starting with a period are skipped.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>SOURCE_DATE_EPOCH</b></p>
<p>If the SOURCE_DATE_EPOCH environment variable is set to a UNIX timestamp, then the {docdate}, {doctime}, {localdate}, and {localtime} attributes are computed in the UTC time zone, with any timestamps newer than SOURCE_DATE_EPOCH replaced by SOURCE_DATE_EPOCH. (This helps software using AsciiDoc to build reproducibly.)</p> <h2>EXAMPLES</h2>
<p>asciidoc asciidoc_file_name.txt</p>
<p>Simply generate an html file from the asciidoc_file_name.txt that is in current directory using asciidoc.</p>
<p>asciidoc -b html5 asciidoc_file_name.txt</p>
<p>Use the -b switch to use one of the proposed backend or another one you installed on your computer.</p>
<p>asciidoc -a data-uri -a icons -a toc -a max-width=55em article.txt</p>
<p>Use the -a switch to set attributes from command-line. AsciiDoc generated its stand-alone HTML user guide containing embedded CSS, JavaScript and images from the AsciiDoc article template with this command.</p>
<p>asciidoc -b html5 -d manpage asciidoc.1.txt</p>
<p>Generating the asciidoc manpage using the html5 backend.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error).</p> <h2>BUGS</h2>
<p>See the AsciiDoc distribution BUGS file.</p> <h2>AUTHOR</h2>
<p>AsciiDoc was originally written by Stuart Rackham. Many people have contributed to it.</p> <h2>RESOURCES</h2>
<p>GitHub: https://github.com/asciidoc/asciidoc-py3/</p>
<p>Main web site: https://asciidoc.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-a2x/">a2x</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2002-2013 Stuart Rackham.</p>
<p>Copyright (C) 2013-2022 AsciiDoc Contributors.</p>
<p>Free use of this software is granted under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
