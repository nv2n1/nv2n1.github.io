---
title: "h8300-hitachi-coff-nm(1)"
name: "h8300-hitachi-coff-nm"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-nm/"
description: "nm – list symbols from object files"
---

<p>nm – list symbols from object files</p> <h2>SYNOPSIS</h2>
<pre><code>nm [-a⎪--debug-syms] [-g⎪--extern-only]
[-B] [-C⎪--demangle[=style]] [-D⎪--dynamic]
[-S⎪--print-size] [-s⎪--print-armap]
[-A⎪-o⎪--print-file-name][--special-syms]
[-n⎪-v⎪--numeric-sort] [-p⎪--no-sort]
[-r⎪--reverse-sort] [--size-sort] [-u⎪--undefined-only]
[-t radix⎪--radix=radix] [-P⎪--portability]
[--target=bfdname] [-fformat⎪--format=format]
[--defined-only] [-l⎪--line-numbers] [--no-demangle]
[-V⎪--version] [-X 32_64] [--help] [objfile...]</code></pre><h2>DESCRIPTION</h2>
<p>GNU <b>nm</b> lists the symbols from object files <i>objfile</i>.... If no object files are listed as arguments, <b>nm</b> assumes the file <i>a.out</i>.</p>
<p>For each symbol, <b>nm</b> shows:</p>
<ul> <li>The symbol value, in the radix selected by options (see below), or hexadecimal by default.</li> <li>The symbol type. At least the following types are used; others are, as well, depending on the object file format. If lowercase, the symbol is local; if uppercase, the symbol is global (external).</li>
</ul> <dl> 
<dt>&quot;A&quot;</dt> 
<dd>The symbol's value is absolute, and will not be changed by further linking.</dd> 
<dt>&quot;B&quot;</dt> 
<dd>The symbol is in the uninitialized data section (known as BSS).</dd> 
<dt>&quot;C&quot;</dt> 
<dd>The symbol is common. Common symbols are uninitialized data. When linking, multiple common symbols may appear with the same name. If the symbol is defined anywhere, the common symbols are treated as undefined references.</dd> 
<dt>&quot;D&quot;</dt> 
<dd>The symbol is in the initialized data section.</dd> 
<dt>&quot;G&quot;</dt> 
<dd>The symbol is in an initialized data section for small objects. Some object file formats permit more efficient access to small data objects, such as a global int variable as opposed to a large global array.</dd> 
<dt>&quot;I&quot;</dt> 
<dd>The symbol is an indirect reference to another symbol. This is a GNU extension to the a.out object file format which is rarely used.</dd> 
<dt>&quot;N&quot;</dt> 
<dd>The symbol is a debugging symbol.</dd> 
<dt>&quot;R&quot;</dt> 
<dd>The symbol is in a read only data section.</dd> 
<dt>&quot;S&quot;</dt> 
<dd>The symbol is in an uninitialized data section for small objects.</dd> 
<dt>&quot;T&quot;</dt> 
<dd>The symbol is in the text (code) section.</dd> 
<dt>&quot;U&quot;</dt> 
<dd>The symbol is undefined.</dd> 
<dt>&quot;V&quot;</dt> 
<dd>The symbol is a weak object. When a weak defined symbol is linked with a normal defined symbol, the normal defined symbol is used with no error. When a weak undefined symbol is linked and the symbol is not defined, the value of the weak symbol becomes zero with no error.</dd> 
<dt>&quot;W&quot;</dt> 
<dd>The symbol is a weak symbol that has not been specifically tagged as a weak object symbol. When a weak defined symbol is linked with a normal defined symbol, the normal defined symbol is used with no error. When a weak undefined symbol is linked and the symbol is not defined, the value of the symbol is determined in a system-specific manner without error. On some systems, uppercase indicates that a default value has been specified.</dd> 
<dt>&quot;-&quot;</dt> 
<dd>The symbol is a stabs symbol in an a.out object file. In this case, the next values printed are the stabs other field, the stabs desc field, and the stab type. Stabs symbols are used to hold debugging information.</dd> 
<dt>&quot;?&quot;</dt> 
<dd>The symbol type is unknown, or object file format specific.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>The symbol name.</dd>
</dl> <h2>OPTIONS</h2>
<p>The long and short forms of options, shown here as alternatives, are equivalent.</p>
<dl> 
<dt><b>-A</b></dt> 
 
<dt><b>-o</b></dt> 
 
<dt><b>--print-file-name</b></dt> 
<dd>Precede each symbol by the name of the input file (or archive member) in which it was found, rather than identifying the input file once only, before all of its symbols.</dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--debug-syms</b></dt> 
<dd>Display all symbols, even debugger-only symbols; normally these are not listed.</dd> 
<dt><b>-B</b></dt> 
<dd>The same as <b>--format=bsd</b> (for compatibility with the MIPS <b>nm</b>).</dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--demangle[=</b><i>style</i><b>]</b></dt> 
<dd>Decode (<i>demangle</i>) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.</dd> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle low-level symbol names. This is the default.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--dynamic</b></dt> 
<dd>Display the dynamic symbols rather than the normal symbols. This is only meaningful for dynamic objects, such as certain types of shared libraries.</dd> 
<dt><b>-f</b> <i>format</i></dt> 
 
<dt><b>--format=</b><i>format</i></dt> 
<dd>Use the output format <i>format</i>, which can be &quot;bsd&quot;, &quot;sysv&quot;, or &quot;posix&quot;. The default is &quot;bsd&quot;. Only the first character of <i>format</i> is significant; it can be either upper or lower case.</dd> 
<dt><b>-g</b></dt> 
 
<dt><b>--extern-only</b></dt> 
<dd>Display only external symbols.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--line-numbers</b></dt> 
<dd>For each symbol, use debugging information to try to find a filename and line number. For a defined symbol, look for the line number of the address of the symbol. For an undefined symbol, look for the line number of a relocation entry which refers to the symbol. If line number information can be found, print it after the other symbol information.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>-v</b></dt> 
 
<dt><b>--numeric-sort</b></dt> 
<dd>Sort symbols numerically by their addresses, rather than alphabetically by their names.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--no-sort</b></dt> 
<dd>Do not bother to sort the symbols in any order; print them in the order encountered.</dd> 
<dt><b>-P</b></dt> 
 
<dt><b>--portability</b></dt> 
<dd>Use the POSIX.2 standard output format instead of the default format. Equivalent to <b>-f posix</b>.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--print-size</b></dt> 
<dd>Print size, not the value, of defined symbols for the &quot;bsd&quot; output format.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--print-armap</b></dt> 
<dd>When listing symbols from archive members, include the index: a mapping (stored in the archive by <b>ar</b> or <b>ranlib</b>) of which modules contain definitions for which names.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--reverse-sort</b></dt> 
<dd>Reverse the order of the sort (whether numeric or alphabetic); let the last come first.</dd> 
<dt><b>--size-sort</b></dt> 
<dd>Sort symbols by size. The size is computed as the difference between the value of the symbol and the value of the symbol with the next higher value. If the &quot;bsd&quot; output format is used the size of the symbol is printed, rather than the value, and <b>-S</b> must be used in order both size and value to be printed.</dd> 
<dt><b>--special-syms</b></dt> 
<dd>Display symbols which have a target-specific special meaning. These symbols are usually used by the target for some special processing and are not normally helpful when included included in the normal symbol lists. For example for ARM targets this option would skip the mapping symbols used to mark transistions between ARM code, THUMB code and data.</dd> 
<dt><b>-t</b> <i>radix</i></dt> 
 
<dt><b>--radix=</b><i>radix</i></dt> 
<dd>Use <i>radix</i> as the radix for printing the symbol values. It must be <b>d</b> for decimal, <b>o</b> for octal, or <b>x</b> for hexadecimal.</dd> 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify an object code format other than your system's default format.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--undefined-only</b></dt> 
<dd>Display only undefined symbols (those external to each object file).</dd> 
<dt><b>--defined-only</b></dt> 
<dd>Display only defined symbols for each object file.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number of <b>nm</b> and exit.</dd> 
<dt><b>-X</b></dt> 
<dd>This option is ignored for compatibility with the AIX version of <b>nm</b>. It takes one parameter which must be the string <b>32_64</b>. The default mode of AIX <b>nm</b> corresponds to <b>-X 32</b>, which is not supported by GNU <b>nm</b>.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a summary of the options to <b>nm</b> and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ar/">ar</a></i>(1), <i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), <i><a href="/docs/linux/man/1-ranlib/">ranlib</a></i>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
