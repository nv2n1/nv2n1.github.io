---

title: "msgfmt(1)"
name: "msgfmt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgfmt/"
description: "msgfmt – compile message catalog to binary format"
---

<p>msgfmt – compile message catalog to binary format</p> <h2>SYNOPSIS</h2>
<pre><code>msgfmt [OPTION] filename.po ...</code></pre><h2>DESCRIPTION</h2>
<p>Generate binary message catalog from textual translation description.</p>
<p>Mandatory arguments to long options are mandatory for short options too. Similarly for optional arguments.</p> <h3>Input file location:</h3>
<dl> 
<dt>filename.po ...</dt> 
<dd>input files</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl>
<p>If input file is -, standard input is read.</p> <h3>Operation mode:</h3>
<dl> 
<dt><b>-j</b>, <b>--java</b></dt> 
<dd>Java mode: generate a Java ResourceBundle class</dd> 
<dt><b>--java2</b></dt> 
<dd>like <b>--java</b>, and assume Java2 (JDK 1.2 or higher)</dd> 
<dt><b>--csharp</b></dt> 
<dd>C# mode: generate a .NET .dll file</dd> 
<dt><b>--csharp-resources</b></dt> 
<dd>C# resources mode: generate a .NET .resources file</dd> 
<dt><b>--tcl</b></dt> 
<dd>Tcl mode: generate a tcl/msgcat .msg file</dd> 
<dt><b>--qt</b></dt> 
<dd>Qt mode: generate a Qt .qm file</dd> 
<dt><b>--desktop</b></dt> 
<dd>Desktop Entry mode: generate a .desktop file</dd> 
<dt><b>--xml</b></dt> 
<dd>XML mode: generate XML file</dd>
</dl> <h3>Output file location:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd> 
<dt><b>--strict</b></dt> 
<dd>enable strict Uniforum mode</dd>
</dl>
<p>If output file is -, output is written to standard output.</p> <h3>Output file location in Java mode:</h3>
<dl> 
<dt><b>-r</b>, <b>--resource</b>=<i>RESOURCE</i></dt> 
<dd>resource name</dd> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>--source</b></dt> 
<dd>produce a .java file, instead of a .class file</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory of classes directory hierarchy</dd>
</dl>
<p>The class name is determined by appending the locale name to the resource name, separated with an underscore. The <b>-d</b> option is mandatory. The class is written under the specified directory.</p> <h3>Output file location in C# mode:</h3>
<dl> 
<dt><b>-r</b>, <b>--resource</b>=<i>RESOURCE</i></dt> 
<dd>resource name</dd> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory for locale dependent .dll files</dd>
</dl>
<p>The <b>-l</b> and <b>-d</b> options are mandatory. The .dll file is written in a subdirectory of the specified directory whose name depends on the locale.</p> <h3>Output file location in Tcl mode:</h3>
<dl> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory of .msg message catalogs</dd>
</dl>
<p>The <b>-l</b> and <b>-d</b> options are mandatory. The .msg file is written in the specified directory.</p> <h3>Desktop Entry mode options:</h3>
<dl> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd> 
<dt><b>--template</b>=<i>TEMPLATE</i></dt> 
<dd>a .desktop file used as a template</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory of .po files</dd> 
<dt><b>-kWORD</b>, <b>--keyword</b>=<i>WORD</i></dt> 
<dd>look for WORD as an additional keyword</dd> 
<dt><b>-k</b>, <b>--keyword</b></dt> 
<dd>do not to use default keywords</dd>
</dl>
<p>The <b>-l</b>, <b>-o</b>, and <b>--template</b> options are mandatory. If <b>-D</b> is specified, input files are read from the directory instead of the command line arguments.</p> <h3>XML mode options:</h3>
<dl> 
<dt><b>-l</b>, <b>--locale</b>=<i>LOCALE</i></dt> 
<dd>locale name, either language or language_COUNTRY</dd> 
<dt><b>-L</b>, <b>--language</b>=<i>NAME</i></dt> 
<dd>recognise the specified XML language</dd> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd> 
<dt><b>--template</b>=<i>TEMPLATE</i></dt> 
<dd>an XML file used as a template</dd> 
<dt><b>-d</b> DIRECTORY</dt> 
<dd>base directory of .po files</dd> 
<dt><b>--replace-text</b></dt> 
<dd>output XML with translated text replacing the original text, not augmenting the original text</dd>
</dl>
<p>The <b>-l</b>, <b>-o</b>, and <b>--template</b> options are mandatory. If <b>-D</b> is specified, input files are read from the directory instead of the command line arguments.</p> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input files are in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input files are in NeXTstep/GNUstep .strings syntax</dd>
</dl> <h3>Input file interpretation:</h3>
<dl> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>perform all the checks implied by <b>--check-format</b>, <b>--check-header</b>, <b>--check-domain</b></dd> 
<dt><b>--check-format</b></dt> 
<dd>check language dependent format strings</dd> 
<dt><b>--check-header</b></dt> 
<dd>verify presence and contents of the header entry</dd> 
<dt><b>--check-domain</b></dt> 
<dd>check for conflicts between domain directives and the <b>--output-file</b> option</dd> 
<dt><b>-C</b>, <b>--check-compatibility</b></dt> 
<dd>check that GNU msgfmt behaves like X/Open msgfmt</dd> 
<dt><b>--check-accelerators</b>[=<i>CHAR</i>]</dt> 
<dd>check presence of keyboard accelerators for menu items</dd> 
<dt><b>-f</b>, <b>--use-fuzzy</b></dt> 
<dd>use fuzzy entries in output</dd>
</dl> <h3>Output details:</h3>
<dl> 
<dt><b>--no-convert</b></dt> 
<dd>don't convert the messages to UTF-8 encoding</dd> 
<dt><b>--no-redundancy</b></dt> 
<dd>don't pre-expand ISO C 99 &lt;inttypes.h&gt; format string directive macros</dd> 
<dt><b>-a</b>, <b>--alignment</b>=<i>NUMBER</i></dt> 
<dd>align strings to NUMBER bytes (default: 1)</dd> 
<dt><b>--endianness</b>=<i>BYTEORDER</i></dt> 
<dd>write out 32-bit numbers in the given byte order (big or little, default depends on platform)</dd> 
<dt><b>--no-hash</b></dt> 
<dd>binary file will not include the hash table</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--statistics</b></dt> 
<dd>print statistics about translations</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity level</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper, Bruno Haible, and Daiki Ueno.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1995-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>msgfmt</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgfmt</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgfmt</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
