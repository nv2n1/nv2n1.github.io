---
title: "h8300-hitachi-coff-c++filt(1)"
name: "h8300-hitachi-coff-c-filt"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-c-filt/"
description: "c++filt – Demangle C++ and Java symbols."
---

<p>c++filt – Demangle C++ and Java symbols.</p> <h2>SYNOPSIS</h2>
<pre><code>c++filt [-_⎪--strip-underscores]
[-j⎪--java]
[-n⎪--no-strip-underscores]
[-p⎪--no-params]
[-s format⎪--format=format]
[--help] [--version] [symbol...]</code></pre><h2>DESCRIPTION</h2>
<p>The C++ and Java languages provides function overloading, which means that you can write many functions with the same name (providing each takes parameters of different types). All C++ and Java function names are encoded into a low-level assembly label (this process is known as <i>mangling</i>). The <b>c++filt</b> [1] program does the inverse mapping: it decodes (<i>demangles</i>) low-level names into user-level names so that the linker can keep these overloaded functions from clashing.</p>
<p>Every alphanumeric word (consisting of letters, digits, underscores, dollars, or periods) seen in the input is a potential label. If the label decodes into a C++ name, the C++ name replaces the low-level name in the output.</p>
<p>You can use <b>c++filt</b> to decipher individual symbols:</p>

<pre>        c++filt &lt;symbol&gt;
</pre>
<p>If no <i>symbol</i> arguments are given, <b>c++filt</b> reads symbol names from the standard input and writes the demangled names to the standard output. All results are printed on the standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-_</b></dt> 
 
<dt><b>--strip-underscores</b></dt> 
<dd>On some systems, both the C and C++ compilers put an underscore in front of every name. For example, the C name &quot;foo&quot; gets the low-level name &quot;_foo&quot;. This option removes the initial underscore. Whether <b>c++filt</b> removes the underscore by default is target dependent.</dd> 
<dt><b>-j</b></dt> 
 
<dt><b>--java</b></dt> 
<dd>Prints demangled names using Java syntax. The default is to use C++ syntax.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-strip-underscores</b></dt> 
<dd>Do not remove the initial underscore.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--no-params</b></dt> 
<dd>When demangling the name of a function, do not display the types of the function's parameters.</dd> 
<dt><b>-s</b> <i>format</i></dt> 
 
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
</dl> <h2>FOOTNOTES</h2>
<dl> 
<dt>1.</dt> 
<dd>MS-DOS does not allow &quot;+&quot; characters in file names, so on MS-DOS this program is named <b>CXXFILT</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
