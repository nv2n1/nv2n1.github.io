---

title: "msginit(1)"
name: "msginit"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msginit/"
description: "msginit – initialize a message catalog"
---

<p>msginit – initialize a message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>msginit [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new PO file, initializing the meta information with values from the user's environment.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>INPUTFILE</i></dt> 
<dd>input POT file</dd>
</dl>
<p>If no input file is given, the current directory is searched for the POT file. If it is -, standard input is read.</p> <h3>Output file location:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified PO file</dd>
</dl>
<p>If no output file is given, it depends on the <b>--locale</b> option or the user's locale setting. If the output file already exists, it is merged with the input file, as if through 'msgmerge'. If it is -, the results are written to standard output.</p> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input file is in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input file is in NeXTstep/GNUstep .strings syntax</dd>
</dl> <h3>Output details:</h3>
<dl> 
<dt><b>-l</b>, <b>--locale</b>=<i>LL_CC[</i>.ENCODING]</dt> 
<dd>set target locale</dd> 
<dt><b>--no-translator</b></dt> 
<dd>assume the PO file is automatically generated</dd> 
<dt><b>--color</b></dt> 
<dd>use colors and other text attributes always</dd> 
<dt><b>--color</b>=<i>WHEN</i></dt> 
<dd>use colors and other text attributes if WHEN. WHEN may be 'always', 'never', 'auto', or 'html'.</dd> 
<dt><b>--style</b>=<i>STYLEFILE</i></dt> 
<dd>specify CSS style rule file for <b>--color</b></dd> 
<dt><b>-p</b>, <b>--properties-output</b></dt> 
<dd>write out a Java .properties file</dd> 
<dt><b>--stringtable-output</b></dt> 
<dd>write out a NeXTstep/GNUstep .strings file</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>NUMBER</i></dt> 
<dd>set output page width</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>do not break long message lines, longer than the output page width, into several lines</dd>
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
<p>The full documentation for <b>msginit</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msginit</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msginit</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
