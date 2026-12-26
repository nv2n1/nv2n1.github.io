---

title: "msgfilter(1)"
name: "msgfilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgfilter/"
description: "msgfilter – edit translations of message catalog"
---

<p>msgfilter – edit translations of message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>msgfilter [OPTION] FILTER
    [FILTER-OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Applies a filter to all translations of a translation catalog.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>INPUTFILE</i></dt> 
<dd>input PO file</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl>
<p>If no input file is given or if it is -, standard input is read.</p> <h3>Output file location:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd>
</dl>
<p>The results are written to standard output if no output file is specified or if it is -.</p>
<p>The FILTER can be any program that reads a translation from standard input and writes a modified translation to standard output.</p> <h3>Filter input and output:</h3>
<dl> 
<dt><b>--newline</b></dt> 
<dd>add a newline at the end of input and remove a newline from the end of output</dd>
</dl> <h3>Useful FILTER-OPTIONs when the FILTER is 'sed':</h3>
<dl> 
<dt><b>-e</b>, <b>--expression</b>=<i>SCRIPT</i></dt> 
<dd>add SCRIPT to the commands to be executed</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>SCRIPTFILE</i></dt> 
<dd>add the contents of SCRIPTFILE to the commands to be executed</dd> 
<dt><b>-n</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>suppress automatic printing of pattern space</dd>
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
<dt><b>--no-escape</b></dt> 
<dd>do not use C escapes in output (default)</dd> 
<dt><b>-E</b>, <b>--escape</b></dt> 
<dd>use C escapes in output, no extended chars</dd> 
<dt><b>--force-po</b></dt> 
<dd>write PO file even if empty</dd> 
<dt><b>--indent</b></dt> 
<dd>indented output style</dd> 
<dt><b>--keep-header</b></dt> 
<dd>keep header entry unmodified, don't filter it</dd> 
<dt><b>--no-location</b></dt> 
<dd>suppress '#: filename:line' lines</dd> 
<dt><b>-n</b>, <b>--add-location</b></dt> 
<dd>preserve '#: filename:line' lines (default)</dd> 
<dt><b>--strict</b></dt> 
<dd>strict Uniforum output style</dd> 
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
<p>The full documentation for <b>msgfilter</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgfilter</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgfilter</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
