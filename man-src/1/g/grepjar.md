---

title: "grepjar(1)"
name: "grepjar"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grepjar/"
description: "grepjar – search files in a jar file for a pattern"
---

<p>grepjar – search files in a jar file for a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>grepjar [-bcinsw] -e PATTERN | PATTERN files...</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;grepjar&quot; program can be used to search files in a jar file for a pattern.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Print byte offset of match.</dd> 
<dt><b>-c</b></dt> 
<dd>Print number of matches.</dd> 
<dt><b>-i</b></dt> 
<dd>Compare case-insensitively.</dd> 
<dt><b>-n</b></dt> 
<dd>Print line number of each match.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress error messages.</dd> 
<dt><b>-w</b></dt> 
<dd>Force <i>PATTERN</i> to match only whole words.</dd> 
<dt><b>-e</b> <i>PATTERN</i></dt> 
<dd>Use <i>PATTERN</i> as regular expression.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help, then exit.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print version number, then exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fastjar/">fastjar</a></i>(1), <i><a href="/docs/linux/man/1-gcj/">gcj</a></i>(1), <i><a href="/docs/linux/man/1-gij/">gij</a></i>(1), <i><a href="/docs/linux/man/7-gfdl/">gfdl</a></i>(7) and the Info entry for <i>gcj</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2007, 2008 Matthias Klose</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. A copy of the license is included in the man page <i><a href="/docs/linux/man/7-gfdl/">gfdl</a></i>(7).</p>
