---

title: "addr2line(1)"
name: "addr2line"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addr2line/"
description: "addr2line – convert addresses or symbol+offset into file names and line numbers"
---

<p>addr2line – convert addresses or symbol+offset into file names and line numbers</p> <h2>SYNOPSIS</h2>
<pre><code>addr2line [-a|--addresses]
  
   [-b bfdname|--target=bfdname]
  
   [-C|--demangle[=style]]
  
   [-r|--no-recurse-limit]
  
   [-R|--recurse-limit]
  
   [-e filename|--exe=filename]
  
   [-f|--functions] [-s|--basename]
  
   [-i|--inlines]
  
   [-p|--pretty-print]
  
   [-j|--section=name]
  
   [-H|--help] [-V|--version]
  
   [addr addr ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>addr2line</b> translates addresses or symbol+offset into file names and line numbers. Given an address or symbol+offset in an executable or an offset in a section of a relocatable object, it uses the debugging information to figure out which file name and line number are associated with it.</p>
<p>The executable or relocatable object to use is specified with the <b>-e</b> option. The default is the file <i>a.out</i>. The section in the relocatable object to use is specified with the <b>-j</b> option.</p>
<p><b>addr2line</b> has two modes of operation.</p>
<p>In the first, hexadecimal addresses or symbol+offset are specified on the command line, and <b>addr2line</b> displays the file name and line number for each address.</p>
<p>In the second, <b>addr2line</b> reads hexadecimal addresses or symbol+offset from standard input, and prints the file name and line number for each address on standard output. In this mode, <b>addr2line</b> may be used in a pipe to convert dynamically chosen addresses.</p>
<p>The format of the output is <b>FILENAME:LINENO</b>. By default each input address generates one line of output.</p>
<p>Two options can generate additional lines before each <b>FILENAME:LINENO</b> line (in that order).</p>
<p>If the <b>-a</b> option is used then a line with the input address is displayed.</p>
<p>If the <b>-f</b> option is used, then a line with the <b>FUNCTIONNAME</b> is displayed. This is the name of the function containing the address.</p>
<p>One option can generate additional lines after the <b>FILENAME:LINENO</b> line.</p>
<p>If the <b>-i</b> option is used and the code at the given address is present there because of inlining by the compiler then additional lines are displayed afterwards. One or two extra lines (if the <b>-f</b> option is used) are displayed for each inlined function.</p>
<p>Alternatively if the <b>-p</b> option is used then each input address generates a single, long, output line containing the address, the function name, the file name and the line number. If the <b>-i</b> option has also been used then any inlined functions will be displayed in the same manner, but on separate lines, and prefixed by the text <b>(inlined by)</b>.</p>
<p>If the file name or function name can not be determined, <b>addr2line</b> will print two question marks in their place. If the line number can not be determined, <b>addr2line</b> will print 0.</p>
<p>When symbol+offset is used, +offset is optional, except when the symbol is ambigious with a hex number. The resolved symbols can be mangled or unmangled, except unmangled symbols with + are not allowed.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent.</p>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--addresses</b></dt> 
<dd>Display the address before the function name, file and line number information. The address is printed with a <b>0x</b> prefix to easily identify it.</dd> 
<dt><b>-b</b> <i>bfdname</i></dt> 
 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify that the object-code format for the object files is <i>bfdname</i>.</dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--demangle[=</b><i>style</i><b>]</b></dt> 
<dd>Decode (<i>demangle</i>) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd> 
<dt><b>-e</b> <i>filename</i></dt> 
 
<dt><b>--exe=</b><i>filename</i></dt> 
<dd>Specify the name of the executable for which addresses should be translated. The default file is <i>a.out</i>.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--functions</b></dt> 
<dd>Display function names as well as file and line number information.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--basenames</b></dt> 
<dd>Display only the base of each file name.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--inlines</b></dt> 
<dd>If the address belongs to a function that was inlined, the source information for all enclosing scopes back to the first non-inlined function will also be printed. For example, if &quot;main&quot; inlines &quot;callee1&quot; which inlines &quot;callee2&quot;, and address is from &quot;callee2&quot;, the source information for &quot;callee1&quot; and &quot;main&quot; will also be printed.</dd> 
<dt><b>-j</b></dt> 
 
<dt><b>--section</b></dt> 
<dd>Read offsets relative to the specified section instead of absolute addresses.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--pretty-print</b></dt> 
<dd>Make the output more human friendly: each location are printed on one line. If option <b>-i</b> is specified, lines for all enclosing scopes are prefixed with <b>(inlined by)</b>.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>-R</b></dt> 
 
<dt><b>--recurse-limit</b></dt> 
 
<dt><b>--no-recurse-limit</b></dt> 
 
<dt><b>--recursion-limit</b></dt> 
 
<dt><b>--no-recursion-limit</b></dt> 
<dd>Enables or disables a limit on the amount of recursion performed whilst demangling strings. Since the name mangling formats allow for an infinite level of recursion it is possible to create strings whose decoding will exhaust the amount of stack space available on the host machine, triggering a memory fault. The limit tries to prevent this from happening by restricting recursion to 2048 levels of nesting. <p>The default is for this limit to be enabled, but disabling it may be necessary in order to demangle truly complicated names. Note however that if the recursion limit is disabled then stack exhaustion is possible and any bug reports about such an event will be rejected.</p> <p>The <b>-r</b> option is a synonym for the <b>--no-recurse-limit</b> option. The <b>-R</b> option is a synonym for the <b>--recurse-limit</b> option.</p> <p>Note this option is only effective if the <b>-C</b> or <b>--demangle</b> option has been enabled.</p> </dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
