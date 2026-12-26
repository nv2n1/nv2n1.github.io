---

title: "msgcat(1)"
name: "msgcat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgcat/"
description: "msgcat – combines several message catalogs"
---

<p>msgcat – combines several message catalogs</p> <h2>SYNOPSIS</h2>
<pre><code>msgcat [OPTION] [INPUTFILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Concatenates and merges the specified PO files. Find messages which are common to two or more of the specified PO files. By using the <b>--more-than</b> option, greater commonality may be requested before messages are printed. Conversely, the <b>--less-than</b> option may be used to specify less commonality before messages are printed (i.e. <b>--less-than</b>=<i>2</i> will only print the unique messages). Translations, comments, extracted comments, and file positions will be cumulated, except that if <b>--use-first</b> is specified, they will be taken from the first PO file to define them.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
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
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd>
</dl>
<p>The results are written to standard output if no output file is specified or if it is -.</p> <h3>Message selection:</h3>
<dl> 
<dt>-&lt;, <b>--less-than</b>=<i>NUMBER</i></dt> 
<dd>print messages with less than this many definitions, defaults to infinite if not set</dd> 
<dt>-&gt;, <b>--more-than</b>=<i>NUMBER</i></dt> 
<dd>print messages with more than this many definitions, defaults to 0 if not set</dd> 
<dt><b>-u</b>, <b>--unique</b></dt> 
<dd>shorthand for <b>--less-than</b>=<i>2</i>, requests that only unique messages be printed</dd>
</dl> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input files are in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input files are in NeXTstep/GNUstep .strings syntax</dd>
</dl> <h3>Output details:</h3>
<dl> 
<dt><b>-t</b>, <b>--to-code</b>=<i>NAME</i></dt> 
<dd>encoding for output</dd> 
<dt><b>--use-first</b></dt> 
<dd>use first available translation for each message, don't merge several translations</dd> 
<dt><b>--lang</b>=<i>CATALOGNAME</i></dt> 
<dd>set 'Language' field in the header entry</dd> 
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
<p>The full documentation for <b>msgcat</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgcat</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgcat</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
