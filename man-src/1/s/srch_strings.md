---

title: "srch_strings(1)"
name: "srch_strings"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srch_strings/"
description: "srch_strings – display printable strings in files"
---

<p><b>srch_strings </b>- display printable strings in files</p> <h2>SYNOPSIS</h2>
<pre><code> srch_strings [options] [files]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b><b>-a</b></b></dt> 
<dd>Scan the entire file, not just the data section.</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>Print the name of the file before each string.</dd> 
<dt><b><b>-n</b> number, <b>-number</b></b></dt> 
<dd>Locate and print any NUL-terminated sequence of at least number characters (default 4).</dd> 
<dt><b><b>-t</b> {o,x,d}</b></dt> 
<dd>Print the location of the string in base 8, 10 or 16.</dd> 
<dt><b><b>-o</b></b></dt> 
<dd>An alias for <b>--radix</b>=o.</dd> 
<dt><b><b>-e</b> {s,S,b,l,B,L}</b></dt> 
<dd>Select character size and endianness: s = 7-bit, S = 8-bit, {b,l} = 16-bit, {B,L} = 32-bit.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Display command line help.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Print the program's version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-strings/">strings</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The SleuthKit is copyright (c) Brian Carrier.</p>
<p>This manual page was written by Martin A. Godisch for Debian GNU/Linux, but may be used by others.</p>
