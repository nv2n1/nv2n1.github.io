---

title: "x86_64-w64-mingw32-windmc(1)"
name: "x86_64-w64-mingw32-windmc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-w64-mingw32-windmc/"
description: "windmc – generates Windows message resources"
---

<p>windmc – generates Windows message resources</p> <h2>SYNOPSIS</h2>
<pre><code>windmc [options] input-file</code></pre><h2>DESCRIPTION</h2>
<p><b>windmc</b> reads message definitions from an input file (.mc) and translate them into a set of output files. The output files may be of four kinds:</p>
<dl> 
<dt>&quot;h&quot;</dt> 
<dd>A C header file containing the message definitions.</dd> 
<dt>&quot;rc&quot;</dt> 
<dd>A resource file compilable by the <b>windres</b> tool.</dd> 
<dt>&quot;bin&quot;</dt> 
<dd>One or more binary files containing the resource data for a specific message language.</dd> 
<dt>&quot;dbg&quot;</dt> 
<dd>A C include file that maps message id's to their symbolic name.</dd>
</dl>
<p>The exact description of these different formats is available in documentation from Microsoft.</p>
<p>When <b>windmc</b> converts from the &quot;mc&quot; format to the &quot;bin&quot; format, &quot;rc&quot;, &quot;h&quot;, and optional &quot;dbg&quot; it is acting like the Windows Message Compiler.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--ascii_in</b></dt> 
<dd>Specifies that the input file specified is ASCII. This is the default behaviour.</dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--ascii_out</b></dt> 
<dd>Specifies that messages in the output &quot;bin&quot; files should be in ASCII format.</dd> 
<dt><b>-b</b></dt> 
 
<dt><b>--binprefix</b></dt> 
<dd>Specifies that &quot;bin&quot; filenames should have to be prefixed by the basename of the source file.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--customflag</b></dt> 
<dd>Sets the customer bit in all message id's.</dd> 
<dt><b>-C</b> <i>codepage</i></dt> 
 
<dt><b>--codepage_in</b> <i>codepage</i></dt> 
<dd>Sets the default codepage to be used to convert input file to UTF16. The default is ocdepage 1252.</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--decimal_values</b></dt> 
<dd>Outputs the constants in the header file in decimal. Default is using hexadecimal output.</dd> 
<dt><b>-e</b> <i>ext</i></dt> 
 
<dt><b>--extension</b> <i>ext</i></dt> 
<dd>The extension for the header file. The default is .h extension.</dd> 
<dt><b>-F</b> <i>target</i></dt> 
 
<dt><b>--target</b> <i>target</i></dt> 
<dd>Specify the BFD format to use for a bin file as output. This is a BFD target name; you can use the <b>--help</b> option to see a list of supported targets. Normally <b>windmc</b> will use the default format, which is the first one listed by the <b>--help</b> option.</dd> 
<dt><b>-h</b> <i>path</i></dt> 
 
<dt><b>--headerdir</b> <i>path</i></dt> 
<dd>The target directory of the generated header file. The default is the current directory.</dd> 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Displays a list of command-line options and then exits.</dd> 
<dt><b>-m</b> <i>characters</i></dt> 
 
<dt><b>--maxlength</b> <i>characters</i></dt> 
<dd>Instructs <b>windmc</b> to generate a warning if the length of any message exceeds the number specified.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--nullterminate</b></dt> 
<dd>Terminate message text in &quot;bin&quot; files by zero. By default they are terminated by CR/LF.</dd> 
<dt><b>-o</b></dt> 
 
<dt><b>--hresult_use</b></dt> 
<dd>Not yet implemented. Instructs &quot;windmc&quot; to generate an OLE2 header file, using HRESULT definitions. Status codes are used if the flag is not specified.</dd> 
<dt><b>-O</b> <i>codepage</i></dt> 
 
<dt><b>--codepage_out</b> <i>codepage</i></dt> 
<dd>Sets the default codepage to be used to output text files. The default is ocdepage 1252.</dd> 
<dt><b>-r</b> <i>path</i></dt> 
 
<dt><b>--rcdir</b> <i>path</i></dt> 
<dd>The target directory for the generated &quot;rc&quot; script and the generated &quot;bin&quot; files that the resource compiler script includes. The default is the current directory.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unicode_in</b></dt> 
<dd>Specifies that the input file is UTF16.</dd> 
<dt><b>-U</b></dt> 
 
<dt><b>--unicode_out</b></dt> 
<dd>Specifies that messages in the output &quot;bin&quot; file should be in UTF16 format. This is the default behaviour.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Prints the version number for <b>windmc</b>.</dd> 
<dt><b>-x</b> <i>path</i></dt> 
 
<dt><b>--xdgb</b> <i>path</i></dt> 
<dd>The path of the &quot;dbg&quot; C include file that maps message id's to the symbolic name. No such file is generated without specifying the switch.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
