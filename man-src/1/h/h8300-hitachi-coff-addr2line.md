---
title: "h8300-hitachi-coff-addr2line(1)"
name: "h8300-hitachi-coff-addr2line"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-addr2line/"
description: "addr2line – convert addresses into file names and line numbers."
---

<p>addr2line – convert addresses into file names and line numbers.</p> <h2>SYNOPSIS</h2>
<pre><code>addr2line [-b bfdname⎪--target=bfdname]
[-C⎪--demangle[=style]]
[-e filename⎪--exe=filename]
[-f⎪--functions] [-s⎪--basename]
[-H⎪--help] [-V⎪--version]
[addr addr ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>addr2line</b> translates program addresses into file names and line numbers. Given an address and an executable, it uses the debugging information in the executable to figure out which file name and line number are associated with a given address.</p>
<p>The executable to use is specified with the <b>-e</b> option. The default is the file <i>a.out</i>.</p>
<p><b>addr2line</b> has two modes of operation.</p>
<p>In the first, hexadecimal addresses are specified on the command line, and <b>addr2line</b> displays the file name and line number for each address.</p>
<p>In the second, <b>addr2line</b> reads hexadecimal addresses from standard input, and prints the file name and line number for each address on standard output. In this mode, <b>addr2line</b> may be used in a pipe to convert dynamically chosen addresses.</p>
<p>The format of the output is <b>FILENAME:LINENO</b>. The file name and line number for each address is printed on a separate line. If the <b>-f</b> option is used, then each <b>FILENAME:LINENO</b> line is preceded by a <b>FUNCTIONNAME</b> line which is the name of the function containing the address.</p>
<p>If the file name or function name can not be determined, <b>addr2line</b> will print two question marks in their place. If the line number can not be determined, <b>addr2line</b> will print 0.</p> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent.</p>
<dl> 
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
</dl> <h2>SEE ALSO</h2>
<p>Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
