---

title: "xgettext(1)"
name: "xgettext"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgettext/"
description: "xgettext – extract gettext strings from source"
---

<p> xgettext &#8211; extract gettext strings from source </p>
<h2>SYNOPSIS</h2>
<p> <code>xgettext</code> [<i>OPTION</i>] [<i>INPUTFILE</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> Extract translatable strings from given input files. </p>
<p> Mandatory arguments to long options are mandatory for short options too. Similarly for optional arguments.</p>
<h3>Input file location:</h3>
<dl>
<dt>INPUTFILE &#8230;</dt>
<dd> input files</dd>
<dt><code>-f</code>, <code>--files-from</code>=<i>FILE</i></dt>
<dd> get list of input files from FILE</dd>
<dt><code>-D</code>, <code>--directory</code>=<i>DIRECTORY</i></dt>
<dd> add DIRECTORY to list for input files search</dd></dl>
<p> If input file is -, standard input is read.</p>
<h3>Output file location:</h3>
<dl>
<dt><code>-d</code>, <code>--default-domain</code>=<i>NAME</i></dt>
<dd> use NAME.po for output (instead of messages.po)</dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILE</i></dt>
<dd> write output to specified file</dd>
<dt><code>-p</code>, <code>--output-dir</code>=<i>DIR</i></dt>
<dd> output files will be placed in directory DIR</dd></dl>
<p> If output file is -, output is written to standard output.</p>
<h3>Choice of input file language:</h3>
<dl>
<dt><code>-L</code>, <code>--language</code>=<i>NAME</i></dt>
<dd> recognise the specified language (C, C++, ObjectiveC, PO, Shell, Python, Lisp, EmacsLisp, librep, Scheme, Smalltalk, Java, JavaProperties, C#, awk, YCP, Tcl, Perl, PHP, GCC-source, NXStringTable, RST, Glade, Lua, JavaScript, Vala, Desktop)</dd>
<dt><code>-C</code>, <code>--c</code>++</dt>
<dd> shorthand for <code>--language</code>=<i>C</i>++</dd></dl>
<p> By default the language is guessed depending on the input file name extension.</p>
<h3>Input file interpretation:</h3>
<dl>
<dt><code>--from-code</code>=<i>NAME</i></dt>
<dd> encoding of input files (except for Python, Tcl, Glade)</dd></dl>
<p> By default the input files are assumed to be in ASCII.</p>
<h3>Operation mode:</h3>
<dl>
<dt><code>-j</code>, <code>--join-existing</code></dt>
<dd> join messages with existing file</dd>
<dt><code>-x</code>, <code>--exclude-file</code>=<i>FILE</i>.po</dt>
<dd> entries from FILE.po are not extracted</dd>
<dt><code>-cTAG</code>, <code>--add-comments</code>=<i>TAG</i></dt>
<dd> place comment blocks starting with TAG and preceding keyword lines in output file</dd>
<dt><code>-c</code>, <code>--add-comments</code></dt>
<dd> place all comment blocks preceding keyword lines in output file</dd>
<dt><code>--check</code>=<i>NAME</i></dt>
<dd> perform syntax check on messages (ellipsis-unicode, space-ellipsis,</dd>
<dd> quote-unicode, bullet-unicode)</dd>
<dt><code>--sentence-end</code>=<i>TYPE</i></dt>
<dd> type describing the end of sentence (single-space, which is the default,</dd>
<dd> or double-space)</dd></dl>
<h3>Language specific options:</h3>
<dl>
<dt><code>-a</code>, <code>--extract-all</code></dt>
<dd> extract all strings (only languages C, C++, ObjectiveC, Shell, Python, Lisp, EmacsLisp, librep, Scheme, Java, C#, awk, Tcl, Perl, PHP, GCC-source, Glade, Lua, JavaScript, Vala)</dd>
<dt><code>-kWORD</code>, <code>--keyword</code>=<i>WORD</i></dt>
<dd> look for WORD as an additional keyword</dd>
<dt><code>-k</code>, <code>--keyword</code></dt>
<dd> do not to use default keywords (only languages C, C++, ObjectiveC, Shell, Python, Lisp, EmacsLisp, librep, Scheme, Java, C#, awk, Tcl, Perl, PHP, GCC-source, Glade, Lua, JavaScript, Vala, Desktop)</dd>
<dt><code>--flag</code>=<i>WORD</i>:ARG:FLAG</dt>
<dd> additional flag for strings inside the argument number ARG of keyword WORD</dd>
<dd> (only languages C, C++, ObjectiveC, Shell, Python, Lisp, EmacsLisp, librep, Scheme, Java, C#, awk, YCP, Tcl, Perl, PHP, GCC-source, Lua, JavaScript, Vala)</dd>
<dt><code>-T</code>, <code>--trigraphs</code></dt>
<dd> understand ANSI C trigraphs for input (only languages C, C++, ObjectiveC)</dd>
<dt><code>--its</code>=<i>FILE</i></dt>
<dd> apply ITS rules from FILE (only XML based languages)</dd>
<dt><code>--qt</code></dt>
<dd> recognize Qt format strings (only language C++)</dd>
<dt><code>--kde</code></dt>
<dd> recognize KDE 4 format strings (only language C++)</dd>
<dt><code>--boost</code></dt>
<dd> recognize Boost format strings (only language C++)</dd>
<dt><code>--debug</code></dt>
<dd> more detailed formatstring recognition result</dd></dl>
<h3>Output details:</h3>
<dl>
<dt><code>--color</code></dt>
<dd> use colors and other text attributes always</dd>
<dt><code>--color</code>=<i>WHEN</i></dt>
<dd> use colors and other text attributes if WHEN. WHEN may be &#8216;always&#8217;, &#8216;never&#8217;, &#8216;auto&#8217;, or &#8216;html&#8217;.</dd>
<dt><code>--style</code>=<i>STYLEFILE</i></dt>
<dd> specify CSS style rule file for <code>--color</code></dd>
<dt><code>-e</code>, <code>--no-escape</code></dt>
<dd> do not use C escapes in output (default)</dd>
<dt><code>-E</code>, <code>--escape</code></dt>
<dd> use C escapes in output, no extended chars</dd>
<dt><code>--force-po</code></dt>
<dd> write PO file even if empty</dd>
<dt><code>-i</code>, <code>--indent</code></dt>
<dd> write the .po file using indented style</dd>
<dt><code>--no-location</code></dt>
<dd> do not write &#8216;#: filename:line&#8217; lines</dd>
<dt><code>-n</code>, <code>--add-location</code></dt>
<dd> generate &#8216;#: filename:line&#8217; lines (default)</dd>
<dt><code>--strict</code></dt>
<dd> write out strict Uniforum conforming .po file</dd>
<dt><code>--properties-output</code></dt>
<dd> write out a Java .properties file</dd>
<dt><code>--stringtable-output</code></dt>
<dd> write out a NeXTstep/GNUstep .strings file</dd>
<dt><code>--itstool</code></dt>
<dd> write out itstool comments</dd>
<dt><code>-w</code>, <code>--width</code>=<i>NUMBER</i></dt>
<dd> set output page width</dd>
<dt><code>--no-wrap</code></dt>
<dd> do not break long message lines, longer than the output page width, into several lines</dd>
<dt><code>-s</code>, <code>--sort-output</code></dt>
<dd> generate sorted output</dd>
<dt><code>-F</code>, <code>--sort-by-file</code></dt>
<dd> sort output by file location</dd>
<dt><code>--omit-header</code></dt>
<dd> don&#8217;t write header with &#8216;msgid &quot;&quot;&#8217; entry</dd>
<dt><code>--copyright-holder</code>=<i>STRING</i></dt>
<dd> set copyright holder in output</dd>
<dt><code>--foreign-user</code></dt>
<dd> omit FSF copyright in output for foreign user</dd>
<dt><code>--package-name</code>=<i>PACKAGE</i></dt>
<dd> set package name in output</dd>
<dt><code>--package-version</code>=<i>VERSION</i></dt>
<dd> set package version in output</dd>
<dt><code>--msgid-bugs-address</code>=<i>EMAIL</i>@ADDRESS</dt>
<dd> set report address for msgid bugs</dd>
<dt><code>-m[STRING]</code>, <code>--msgstr-prefix</code>[=<i>STRING</i>]</dt>
<dd> use STRING or &quot;&quot; as prefix for msgstr values</dd>
<dt><code>-M[STRING]</code>, <code>--msgstr-suffix</code>[=<i>STRING</i>]</dt>
<dd> use STRING or &quot;&quot; as suffix for msgstr values</dd></dl>
<h3>Informative output:</h3>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> display this help and exit</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> output version information and exit</dd></dl>
<h2>AUTHOR</h2>
<p> Written by Ulrich Drepper.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;bug-gnu-gettext [at] gnu.org&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 1995-1998, 2000-2016 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>xgettext</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>xgettext</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info xgettext</code></dd></dl>
<p> should give you access to the complete manual. </p>
