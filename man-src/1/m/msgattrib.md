---

title: "msgattrib(1)"
name: "msgattrib"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgattrib/"
description: "msgattrib – attribute matching and manipulation on message catalog"
---

<p>msgattrib – attribute matching and manipulation on message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>msgattrib [OPTION] [INPUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Filters the messages of a translation catalog according to their attributes, and manipulates the attributes.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
<dl> 
<dt>INPUTFILE</dt> 
<dd>input PO file</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl>
<p>If no input file is given or if it is -, standard input is read.</p> <h3>Output file location:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd>
</dl>
<p>The results are written to standard output if no output file is specified or if it is -.</p> <h3>Message selection:</h3>
<dl> 
<dt><b>--translated</b></dt> 
<dd>keep translated, remove untranslated messages</dd> 
<dt><b>--untranslated</b></dt> 
<dd>keep untranslated, remove translated messages</dd> 
<dt><b>--no-fuzzy</b></dt> 
<dd>remove 'fuzzy' marked messages</dd> 
<dt><b>--only-fuzzy</b></dt> 
<dd>keep 'fuzzy' marked messages</dd> 
<dt><b>--no-obsolete</b></dt> 
<dd>remove obsolete #~ messages</dd> 
<dt><b>--only-obsolete</b></dt> 
<dd>keep obsolete #~ messages</dd>
</dl> <h3>Attribute manipulation:</h3>
<dl> 
<dt><b>--set-fuzzy</b></dt> 
<dd>set all messages 'fuzzy'</dd> 
<dt><b>--clear-fuzzy</b></dt> 
<dd>set all messages non-'fuzzy'</dd> 
<dt><b>--set-obsolete</b></dt> 
<dd>set all messages obsolete</dd> 
<dt><b>--clear-obsolete</b></dt> 
<dd>set all messages non-obsolete</dd> 
<dt><b>--previous</b></dt> 
<dd>when setting 'fuzzy', keep previous msgids of translated messages.</dd> 
<dt><b>--clear-previous</b></dt> 
<dd>remove the &quot;previous msgid&quot; from all messages</dd> 
<dt><b>--empty</b></dt> 
<dd>when removing 'fuzzy', also set msgstr empty</dd> 
<dt><b>--only-file</b>=<i>FILE</i>.po</dt> 
<dd>manipulate only entries listed in FILE.po</dd> 
<dt><b>--ignore-file</b>=<i>FILE</i>.po</dt> 
<dd>manipulate only entries not listed in FILE.po</dd> 
<dt><b>--fuzzy</b></dt> 
<dd>synonym for <b>--only-fuzzy</b> <b>--clear-fuzzy</b></dd> 
<dt><b>--obsolete</b></dt> 
<dd>synonym for <b>--only-obsolete</b> <b>--clear-obsolete</b></dd>
</dl> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input file is in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input file is in NeXTstep/GNUstep .strings syntax</dd>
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
<dt><b>-p</b>, <b>--properties-output</b></dt> 
<dd>write out a Java .properties file</dd> 
<dt><b>--stringtable-output</b></dt> 
<dd>write out a NeXTstep/GNUstep .strings file</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>NUMBER</i></dt> 
<dd>set output page width</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>do not break long message lines, longer than the output page width, into several lines</dd> 
<dt><b>-s</b>, <b>--sort-output</b></dt> 
<dd>generate sorted output</dd> 
<dt><b>-F</b>, <b>--sort-by-file</b></dt> 
<dd>sort output by file location</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>msgattrib</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgattrib</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgattrib</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
