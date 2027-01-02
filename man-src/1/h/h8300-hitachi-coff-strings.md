---
title: "h8300-hitachi-coff-strings(1)"
name: "h8300-hitachi-coff-strings"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-strings/"
description: "strings – print the strings of printable characters in files."
---

<p>strings – print the strings of printable characters in files.</p> <h2>SYNOPSIS</h2>
<pre><code>strings [-afov] [-min-len]
[-n min-len] [--bytes=min-len]
[-t radix] [--radix=radix]
[-e encoding] [--encoding=encoding]
[-] [--all] [--print-file-name]
[--target=bfdname]
[--help] [--version] file...</code></pre><h2>DESCRIPTION</h2>
<p>For each <i>file</i> given, GNU <b>strings</b> prints the printable character sequences that are at least 4 characters long (or the number given with the options below) and are followed by an unprintable character. By default, it only prints the strings from the initialized and loaded sections of object files; for other types of files, it prints the strings from the whole file.</p>
<p><b>strings</b> is mainly useful for determining the contents of non-text files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--all</b></dt> 
 
<dt><b>-</b></dt> 
<dd>Do not scan only the initialized and loaded sections of object files; scan the whole files.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--print-file-name</b></dt> 
<dd>Print the name of the file before each string.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a summary of the program usage on the standard output and exit.</dd> 
<dt><b>-</b><i>min-len</i></dt> 
 
<dt><b>-n</b> <i>min-len</i></dt> 
 
<dt><b>--bytes=</b><i>min-len</i></dt> 
<dd>Print sequences of characters that are at least <i>min-len</i> characters long, instead of the default 4.</dd> 
<dt><b>-o</b></dt> 
<dd>Like <b>-t o</b>. Some other versions of <b>strings</b> have <b>-o</b> act like <b>-t d</b> instead. Since we can not be compatible with both ways, we simply chose one.</dd> 
<dt><b>-t</b> <i>radix</i></dt> 
 
<dt><b>--radix=</b><i>radix</i></dt> 
<dd>Print the offset within the file before each string. The single character argument specifies the radix of the offset---<b>o</b> for octal, <b>x</b> for hexadecimal, or <b>d</b> for decimal.</dd> 
<dt><b>-e</b> <i>encoding</i></dt> 
 
<dt><b>--encoding=</b><i>encoding</i></dt> 
<dd>Select the character encoding of the strings that are to be found. Possible values for <i>encoding</i> are: <b>s</b> = single-7-bit-byte characters (ASCII, ISO 8859, etc., default), <b>S</b> = single-8-bit-byte characters, <b>b</b> = 16-bit bigendian, <b>l</b> = 16-bit littleendian, <b>B</b> = 32-bit bigendian, <b>L</b> = 32-bit littleendian. Useful for finding wide character strings.</dd> 
<dt><b>--target=</b><i>bfdname</i></dt> 
<dd>Specify an object code format other than your system's default format.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print the program version number on the standard output and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ar/">ar</a></i>(1), <i><a href="/docs/linux/man/1-nm/">nm</a></i>(1), <i><a href="/docs/linux/man/1-objdump/">objdump</a></i>(1), <i><a href="/docs/linux/man/1-ranlib/">ranlib</a></i>(1), <i><a href="/docs/linux/man/1-readelf/">readelf</a></i>(1) and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>
