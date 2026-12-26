---

title: "msgunfmt(1)"
name: "msgunfmt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgunfmt/"
description: "msgunfmt – uncompile message catalog from binary format"
---

<p>msgunfmt – uncompile message catalog from binary format</p> <h2>SYNOPSIS</h2>
<pre><code>msgunfmt [OPTION] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Convert binary message catalog to Uniforum style .po file.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Operation mode:</h3>
<dl> 
<dt><b>-j</b>, <b>--java</b></dt> 
<dd>Java mode: input is a Java ResourceBundle class</dd> 
<dt><b>--csharp</b></dt> 
<dd>C# mode: input is a .NET .dll file</dd> 
<dt><b>--csharp-resources</b></dt> 
<dd>C# resources mode: input is a .NET .resources file</dd> 
<dt><b>--tcl</b></dt> 
<dd>Tcl mode: input is a tcl/msgcat .msg file</dd>
</dl> <h3>Input file location:</h3>
<dl> 
<dt>FILE ...</dt> 
<dd>input .mo files</dd>
</dl>
<p>If no input file is given or if it is -, standard input is read.</p> <h3>Input file location in Java mode:</h3>
<dl> 
<dt><b>-r</b>, <b>--resource</b>=<i>RESOURCE</i></dt> 
<dd>resource name</dd> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd>
</dl>
<p>The class name is determined by appending the locale name to the resource name, separated with an underscore. The class is located using the CLASSPATH.</p> <h3>Input file location in C# mode:</h3>
<dl> 
<dt><b>-r</b>, <b>--resource</b>=<i>RESOURCE</i></dt> 
<dd>resource name</dd> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory for locale dependent .dll files</dd>
</dl>
<p>The <b>-l</b> and <b>-d</b> options are mandatory. The .dll file is located in a subdirectory of the specified directory whose name depends on the locale.</p> <h3>Input file location in Tcl mode:</h3>
<dl> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory of .msg message catalogs</dd>
</dl>
<p>The <b>-l</b> and <b>-d</b> options are mandatory. The .msg file is located in the specified directory.</p> <h3>Output file location:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd>
</dl>
<p>The results are written to standard output if no output file is specified or if it is -.</p> <h3>Output details:</h3>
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
<dd>write indented output style</dd> 
<dt><b>--strict</b></dt> 
<dd>write strict uniforum style</dd> 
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
<p>The full documentation for <b>msgunfmt</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgunfmt</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgunfmt</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
