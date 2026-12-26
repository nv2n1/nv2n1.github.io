---

title: "xgettext(1)"
name: "xgettext"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgettext/"
description: "xgettext – extract gettext strings from source"
---

<p>xgettext – extract gettext strings from source</p> <h2>SYNOPSIS</h2>
<pre><code>xgettext [OPTION] [INPUTFILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Extract translatable strings from given input files.</p>
<p>Mandatory arguments to long options are mandatory for short options too. Similarly for optional arguments.</p> <h3>Input file location:</h3>
<dl> 
<dt>INPUTFILE ...</dt> 
<dd>input files</dd> 
<dt><b>-f</b>, <b>--files-from</b>=<i>FILE</i></dt> 
<dd>get list of input files from FILE</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl>
<p>If input file is -, standard input is read.</p> <h3>Output file location:</h3>
<dl> 
<dt><b>-d</b>, <b>--default-domain</b>=<i>NAME</i></dt> 
<dd>use NAME.po for output (instead of messages.po)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd> 
<dt><b>-p</b>, <b>--output-dir</b>=<i>DIR</i></dt> 
<dd>output files will be placed in directory DIR</dd>
</dl>
<p>If output file is -, output is written to standard output.</p> <h3>Choice of input file language:</h3>
<dl> 
<dt><b>-L</b>, <b>--language</b>=<i>NAME</i></dt> 
<dd>recognise the specified language (C, C++, ObjectiveC, PO, Python, Java, JavaProperties, C#, JavaScript, TypeScript, TSX, Scheme, Guile, Lisp, EmacsLisp, librep, Rust, Go, Ruby, Shell, awk, Lua, Modula-2, D, OCaml, Smalltalk, Vala, Tcl, Perl, PHP, GCC-source, YCP, NXStringTable, RST, RSJ, Glade, GSettings, Desktop)</dd> 
<dt><b>-C</b>, <b>--c</b>++</dt> 
<dd>shorthand for <b>--language</b>=<i>C</i>++</dd>
</dl>
<p>By default the language is guessed depending on the input file name extension.</p> <h3>Input file interpretation:</h3>
<dl> 
<dt><b>--from-code</b>=<i>NAME</i></dt> 
<dd>encoding of input files (except for Python, Tcl, Glade)</dd>
</dl>
<p>By default the input files are assumed to be in ASCII.</p> <h3>Operation mode:</h3>
<dl> 
<dt><b>-j</b>, <b>--join-existing</b></dt> 
<dd>join messages with existing file</dd> 
<dt><b>-x</b>, <b>--exclude-file</b>=<i>FILE</i>.po</dt> 
<dd>entries from FILE.po are not extracted</dd> 
<dt><b>-cTAG</b>, <b>--add-comments</b>=<i>TAG</i></dt> 
<dd>place comment blocks starting with TAG and preceding keyword lines in output file</dd> 
<dt><b>-c</b>, <b>--add-comments</b></dt> 
<dd>place all comment blocks preceding keyword lines in output file</dd> 
<dt><b>--check</b>=<i>NAME</i></dt> 
<dd>perform syntax check on messages (ellipsis-unicode, space-ellipsis,</dd>
<dd>quote-unicode, bullet-unicode)</dd></dl>
<dl> 
<dt><b>--no-check</b>=<i>NAME</i></dt> 
<dd>don't perform syntax check on messages (url, email)</dd> 
<dt><b>--sentence-end</b>=<i>TYPE</i></dt> 
<dd>type describing the end of sentence (single-space, which is the default,</dd>
<dd>or double-space)</dd></dl> <h3>Language specific options:</h3>
<dl> 
<dt><b>-a</b>, <b>--extract-all</b></dt> 
<dd>extract all strings (only languages C, C++, ObjectiveC, Python, Java, C#, JavaScript, TypeScript, TSX, Scheme, Guile, Lisp, EmacsLisp, librep, Rust, Go, Shell, awk, Lua, Modula-2, D, OCaml, Vala, Tcl, Perl, PHP, GCC-source, Glade, GSettings)</dd> 
<dt><b>-kWORD</b>, <b>--keyword</b>=<i>WORD</i></dt> 
<dd>look for WORD as an additional keyword</dd> 
<dt><b>-k</b>, <b>--keyword</b></dt> 
<dd>do not to use default keywords (only languages C, C++, ObjectiveC, Python, Java, C#, JavaScript, TypeScript, TSX, Scheme, Guile, Lisp, EmacsLisp, librep, Rust, Go, Shell, awk, Lua, Modula-2, D, OCaml, Vala, Tcl, Perl, PHP, GCC-source, Glade, GSettings, Desktop)</dd> 
<dt><b>--flag</b>=<i>WORD</i>:ARG:FLAG</dt> 
<dd>additional flag for strings inside the argument number ARG of keyword WORD</dd> 
<dt>(only languages C, C++, ObjectiveC, Python,</dt> 
<dd>Java, C#, JavaScript, TypeScript, TSX, Scheme, Guile, Lisp, EmacsLisp, librep, Rust, Go, Shell, awk, Lua, Modula-2, D, OCaml, Vala, Tcl, Perl, PHP, GCC-source, YCP)</dd> 
<dt><b>--tag</b>=<i>WORD</i>:FORMAT</dt> 
<dd>defines the behaviour of tagged template literals with tag WORD</dd>
<dd>(only language JavaScript)</dd></dl>
<dl> 
<dt><b>-T</b>, <b>--trigraphs</b></dt> 
<dd>understand ANSI C trigraphs for input (deprecated; only languages C, C++, ObjectiveC)</dd> 
<dt><b>--its</b>=<i>FILE</i></dt> 
<dd>apply ITS rules from FILE (only XML based languages)</dd> 
<dt><b>--qt</b></dt> 
<dd>recognize Qt format strings (only language C++)</dd> 
<dt><b>--kde</b></dt> 
<dd>recognize KDE 4 format strings (only language C++)</dd> 
<dt><b>--boost</b></dt> 
<dd>recognize Boost format strings (only language C++)</dd> 
<dt><b>--debug</b></dt> 
<dd>more detailed formatstring recognition result</dd>
</dl> <h3>Output details:</h3>
<dl> 
<dt><b>--color</b></dt> 
<dd>use colors and other text attributes always</dd> 
<dt><b>--color</b>=<i>WHEN</i></dt> 
<dd>use colors and other text attributes if WHEN. WHEN may be 'always', 'never', 'auto', or 'html'.</dd> 
<dt><b>--style</b>=<i>STYLEFILE</i></dt> 
<dd>specify CSS style rule file for <b>--color</b></dd> 
<dt><b>-e</b>, <b>--no-escape</b></dt> 
<dd>do not use C escapes in output (default)</dd> 
<dt><b>-E</b>, <b>--escape</b></dt> 
<dd>use C escapes in output, no extended chars</dd> 
<dt><b>--force-po</b></dt> 
<dd>write PO file even if empty</dd> 
<dt><b>-i</b>, <b>--indent</b></dt> 
<dd>write the .po file using indented style</dd> 
<dt><b>--no-location</b></dt> 
<dd>do not write '#: filename:line' lines</dd> 
<dt><b>-n</b>, <b>--add-location</b></dt> 
<dd>generate '#: filename:line' lines (default)</dd> 
<dt><b>--strict</b></dt> 
<dd>write out strict Uniforum conforming .po file</dd> 
<dt><b>--properties-output</b></dt> 
<dd>write out a Java .properties file</dd> 
<dt><b>--stringtable-output</b></dt> 
<dd>write out a NeXTstep/GNUstep .strings file</dd> 
<dt><b>--itstool</b></dt> 
<dd>write out itstool comments</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>NUMBER</i></dt> 
<dd>set output page width</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>do not break long message lines, longer than the output page width, into several lines</dd> 
<dt><b>-s</b>, <b>--sort-output</b></dt> 
<dd>generate sorted output (deprecated)</dd> 
<dt><b>-F</b>, <b>--sort-by-file</b></dt> 
<dd>sort output by file location</dd> 
<dt><b>--omit-header</b></dt> 
<dd>don't write header with 'msgid &quot;&quot;' entry</dd> 
<dt><b>--no-git</b></dt> 
<dd>don't use the git program to produce a reproducible 'POT-Creation-Date' field in the output.</dd> 
<dt><b>--copyright-holder</b>=<i>STRING</i></dt> 
<dd>set copyright holder in output</dd> 
<dt><b>--foreign-user</b></dt> 
<dd>omit FSF copyright in output for foreign user</dd> 
<dt><b>--package-name</b>=<i>PACKAGE</i></dt> 
<dd>set package name in output</dd> 
<dt><b>--package-version</b>=<i>VERSION</i></dt> 
<dd>set package version in output</dd> 
<dt><b>--msgid-bugs-address</b>=<i>EMAIL</i>@ADDRESS</dt> 
<dd>set report address for msgid bugs</dd> 
<dt><b>--generated</b>=<i>FILE</i></dt> 
<dd>Declares that the given FILE is generated and therefore should not have an influence on the 'POT-Creation-Date' field in the output.</dd> 
<dt><b>--reference</b>=<i>FILE</i></dt> 
<dd>Declares that the output depends on the contents of the given FILE. This has an influence on the 'POT-Creation-Date' field in the output.</dd> 
<dt><b>-m[STRING]</b>, <b>--msgstr-prefix</b>[=<i>STRING</i>]</dt> 
<dd>use STRING or &quot;&quot; as prefix for msgstr values</dd> 
<dt><b>-M[STRING]</b>, <b>--msgstr-suffix</b>[=<i>STRING</i>]</dt> 
<dd>use STRING or &quot;&quot; as suffix for msgstr values</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity level</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper and Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1995-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>xgettext</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>xgettext</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info xgettext</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
