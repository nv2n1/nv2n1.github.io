---

title: "geany(1)"
name: "geany"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geany/"
description: "Geany – a small and lightweight IDE"
---

<p>Geany – a small and lightweight IDE</p> <h2>SYNOPSIS</h2>
<pre><code>geany [option] [+number] [files ...]</code></pre><h2>DESCRIPTION</h2>
<p>Geany is a small and fast editor with basic features of an integrated development environment.</p>
<p>Some of its features: syntax highlighting, code completion, code folding, symbol/tag lists and many supported filetypes like C(++), Java, PHP, HTML, DocBook, Perl and more.</p>
<p>Homepage: https://www.geany.org/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b></b> <b>files ...</b> </dt> 
<dd>A space-separated list of filenames. Absolute and relative filenames can be used. Geany also recognises line and column information when appended to the filename with colons, e.g. &quot;geany foo.bar:10:5&quot; will open the file foo.bar and place the cursor in line 10 at column 5.</dd> 
<dt><b></b> <b></b> </dt> 
<dd>Projects can also be opened but a project file (*.geany) must be the first non-option argument. All additionally given files are ignored.</dd> 
<dt><b></b> <b>+number</b> </dt> 
<dd>Set initial line <i>number</i> for the first opened file (same as --line, do not put a space between the + sign and the number). E.g. &quot;geany +7 foo.bar&quot; will open the file foo.bar and place the cursor in line 7.</dd> 
<dt><b></b> <b>--column</b> </dt> 
<dd>Set initial column number for the first opened file (useful in conjunction with --line).</dd> 
<dt><b>-c</b>, <b>--config</b> </dt> 
<dd>Use an alternate configuration directory. Default configuration directory is ~/.config/geany/ and there resides geany.conf and some template files.</dd> 
<dt><b></b> <b>--ft-names</b> </dt> 
<dd>Print a list of Geany's internal filetype names (useful snippets configuration).</dd> 
<dt><b>-g</b>, <b>--generate-tags</b> </dt> 
<dd>Generate a global tags file (see documentation).</dd> 
<dt><b>-P</b>, <b>--no-preprocessing</b> </dt> 
<dd>Don't preprocess C/C++ files when generating tags.</dd> 
<dt><b>-i</b>, <b>--new-instance</b> </dt> 
<dd>Don't open files in a running instance, force opening a new instance. Only available if Geany was compiled with support for Sockets.</dd> 
<dt><b>-l</b>, <b>--line</b> </dt> 
<dd>Set initial line number for the first opened file.</dd> 
<dt><b></b> <b>--list-documents</b> </dt> 
<dd>Return a list of open documents in a running Geany instance. This can be used to read the currently opened documents in Geany from an external script or tool. The returned list is separated by newlines (LF) and consists of the full, UTF-8 encoded filenames of the documents. Only available if Geany was compiled with support for Sockets.</dd> 
<dt><b>-m</b>, <b>--no-msgwin</b> </dt> 
<dd>Don't show the message window. Use this option if you don't need compiler messages or VTE support.</dd> 
<dt><b>-n</b>, <b>--no-ctags</b> </dt> 
<dd>Don't load symbol completion and call tip data. Use this option, if you don't want to use them. For more information please see documentation.</dd> 
<dt><b>-p</b>, <b>--no-plugins</b> </dt> 
<dd>Don't load plugin support.</dd> 
<dt><b></b> <b>--print-prefix</b> </dt> 
<dd>Print installation prefix, the data directory, the lib directory and the locale directory (in this order) to stdout, each per line. This is mainly intended for plugin authors to detect installation paths.</dd> 
<dt><b>-r</b>, <b>--read-only</b> </dt> 
<dd>Open all files given on the command line in read-only mode. This only applies to files opened explicitly from the command line, so files from previous sessions or project files are unaffected.</dd> 
<dt><b>-s</b>, <b>--no-session</b> </dt> 
<dd>Don't load the previous session's files.</dd> 
<dt><b>-t</b>, <b>--no-terminal</b> </dt> 
<dd>Don't load terminal support. Use this option, if you don't want to load the virtual terminal emulator widget at startup. If you don't have libvte.so.4 installed, then terminal-support is automatically disabled. Only available if Geany was compiled with support for VTE.</dd> 
<dt><b></b> <b>--socket-file</b> </dt> 
<dd>Use this socket filename for communication with a running Geany instance</dd> 
<dt><b></b> <b>--vte-lib</b> </dt> 
<dd>Specify explicitly the path including filename or only the filename to the VTE library, e.g. /usr/lib/libvte.so or libvte.so. This option is only needed, when the autodetection doesn't work. Only available if Geany was compiled with support for VTE.</dd> 
<dt><b>-v</b>, <b>--verbose</b> </dt> 
<dd>Be verbose (print useful status messages).</dd> 
<dt><b>-V</b>, <b>--version</b> </dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-?</b>, <b>--help</b> </dt> 
<dd>Show help information and exit.</dd>
</dl>
<p>Geany supports all generic GTK options, a list is available on the help screen.</p> <h2>AUTHOR</h2>
<p>This manual page was written by the Geany developer team. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2.</p>
<p>The complete text of the GNU General Public License can be found in /usr/share/geany/GPL-2.</p>
