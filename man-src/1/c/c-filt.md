---
title: "c++filt(1)"
name: "c-filt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-c-filt/"
description: "c++filt – demangle C++ and Java symbols"
---

<p>c++filt – demangle C++ and Java symbols</p> <h2>SYNOPSIS</h2>
<pre><code>c++filt [-_|--strip-underscore]
  
   [-n|--no-strip-underscore]
  
   [-p|--no-params]
  
   [-t|--types]
  
   [-i|--no-verbose]
  
   [-r|--no-recurse-limit]
  
   [-R|--recurse-limit]
  
   [-s format|--format=format]
  
   [--help] [--version] [symbol...]</code></pre><h2>DESCRIPTION</h2>
<p>The C++ and Java languages provide function overloading, which means that you can write many functions with the same name, providing that each function takes parameters of different types. In order to be able to distinguish these similarly named functions C++ and Java encode them into a low-level assembler name which uniquely identifies each different version. This process is known as <i>mangling</i>. The <b>c++filt</b> [1] program does the inverse mapping: it decodes (<i>demangles</i>) low-level names into user-level names so that they can be read.</p>
<p>Every alphanumeric word (consisting of letters, digits, underscores, dollars, or periods) seen in the input is a potential mangled name. If the name decodes into a C++ name, the C++ name replaces the low-level name in the output, otherwise the original word is output. In this way you can pass an entire assembler source file, containing mangled names, through <b>c++filt</b> and see the same source file containing demangled names.</p>
<p>You can also use <b>c++filt</b> to decipher individual symbols by passing them on the command line:</p>

<pre>        c++filt &lt;symbol&gt;
</pre>
<p>If no <i>symbol</i> arguments are given, <b>c++filt</b> reads symbol names from the standard input instead. All the results are printed on the standard output. The difference between reading names from the command line versus reading names from the standard input is that command-line arguments are expected to be just mangled names and no checking is performed to separate them from surrounding text. Thus for example:</p>

<pre>        c++filt -n _Z1fv
</pre>
<p>will work and demangle the name to &quot;f()&quot; whereas:</p>

<pre>        c++filt -n _Z1fv,
</pre>
<p>will not work. (Note the extra comma at the end of the mangled name which makes it invalid). This command however will work:</p>

<pre>        echo _Z1fv, | c++filt -n
</pre>
<p>and will display &quot;f(),&quot;, i.e., the demangled name followed by a trailing comma. This behaviour is because when the names are read from the standard input it is expected that they might be part of an assembler source file where there might be extra, extraneous characters trailing after a mangled name. For example:</p>

<pre>            .type   _Z1fv, @function
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-_</b></dt> 
<dd></dd> 
<dt><b>--strip-underscore</b></dt> 
<dd>On some systems, both the C and C++ compilers put an underscore in front of every name. For example, the C name &quot;foo&quot; gets the low-level name &quot;_foo&quot;. This option removes the initial underscore. Whether <b>c++filt</b> removes the underscore by default is target dependent.</dd> 
<dt><b>-n</b></dt> 
<dd></dd> 
<dt><b>--no-strip-underscore</b></dt> 
<dd>Do not remove the initial underscore.</dd> 
<dt><b>-p</b></dt> 
<dd></dd> 
<dt><b>--no-params</b></dt> 
<dd>When demangling the name of a function, do not display the types of the function's parameters.</dd> 
<dt><b>-t</b></dt> 
<dd></dd> 
<dt><b>--types</b></dt> 
<dd>Attempt to demangle types as well as function names. This is disabled by default since mangled types are normally only used internally in the compiler, and they can be confused with non-mangled names. For example, a function called &quot;a&quot; treated as a mangled type name would be demangled to &quot;signed char&quot;.</dd> 
<dt><b>-i</b></dt> 
<dd></dd> 
<dt><b>--no-verbose</b></dt> 
<dd>Do not include implementation details (if any) in the demangled output.</dd> 
<dt><b>-r</b></dt> 
<dd></dd> 
<dt><b>-R</b></dt> 
<dd></dd> 
<dt><b>--recurse-limit</b></dt> 
<dd></dd> 
<dt><b>--no-recurse-limit</b></dt> 
<dd></dd> 
<dt><b>--recursion-limit</b></dt> 
<dd></dd> 
<dt><b>--no-recursion-limit</b></dt> 
<dd>Enables or disables a limit on the amount of recursion performed whilst demangling strings. Since the name mangling formats allow for an infinite level of recursion it is possible to create strings whose decoding will exhaust the amount of stack space available on the host machine, triggering a memory fault. The limit tries to prevent this from happening by restricting recursion to 2048 levels of nesting. <p>The default is for this limit to be enabled, but disabling it may be necessary in order to demangle truly complicated names. Note however that if the recursion limit is disabled then stack exhaustion is possible and any bug reports about such an event will be rejected.</p> <p>The <b>-r</b> option is a synonym for the <b>--no-recurse-limit</b> option. The <b>-R</b> option is a synonym for the <b>--recurse-limit</b> option.</p> </dd> 
<dt><b>-s</b> <i>format</i></dt> 
<dd></dd> 
<dt><b>--format=</b><i>format</i></dt> 
<dd><b>c++filt</b> can decode various methods of mangling, used by different compilers. The argument to this option selects which method it uses:</dd>
</dl> <dl> 
<dt>&quot;auto&quot;</dt> 
<dd>Automatic selection based on executable (the default method)</dd> 
<dt>&quot;gnu&quot;</dt> 
<dd>the one used by the GNU C++ compiler (g++)</dd> 
<dt>&quot;lucid&quot;</dt> 
<dd>the one used by the Lucid compiler (lcc)</dd> 
<dt>&quot;arm&quot;</dt> 
<dd>the one specified by the C++ Annotated Reference Manual</dd> 
<dt>&quot;hp&quot;</dt> 
<dd>the one used by the HP compiler (aCC)</dd> 
<dt>&quot;edg&quot;</dt> 
<dd>the one used by the EDG compiler</dd> 
<dt>&quot;gnu-v3&quot;</dt> 
<dd>the one used by the GNU C++ compiler (g++) with the V3 ABI.</dd> 
<dt>&quot;java&quot;</dt> 
<dd>the one used by the GNU Java compiler (gcj)</dd> 
<dt>&quot;gnat&quot;</dt> 
<dd>the one used by the GNU Ada compiler (GNAT).</dd>
</dl> 
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a summary of the options to <b>c++filt</b> and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>c++filt</b> and exit.</dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>FOOTNOTES</h2>
<dl> 
<dt>1.</dt> 
<dd>MS-DOS does not allow &quot;+&quot; characters in file names, so on MS-DOS this program is named <b>CXXFILT</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
