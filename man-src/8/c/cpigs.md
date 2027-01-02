---
title: "cpigs(8)"
name: "cpigs"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cpigs/"
description: "cpigs – Show which installed packages occupy the most variable space"
---

<p>cpigs – Show which installed packages occupy the most variable space</p> <h2>SYNOPSIS</h2>
<pre><code>cpigs [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>cpigs</b> sorts the installed packages by size from the <i>cruft-ng</i> database and outputs the largest ones. Per default dpigs displays the largest 10 packages. You can change this value by using the <b>-n</b> option (see OPTIONS).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[-n]</b> <i>N</i></dt> 
<dd>Display the N largest packages on the system (default 10).</dd> 
<dt><b>-c</b></dt> 
<dd>Export in a plain .csv format, only the volatile files.</dd> 
<dt><b>-C</b></dt> 
<dd>Export the whole system statuc in same .csv format, also include static files managed by <b>dpkg</b>.</dd> 
<dt><b>-e</b></dt> 
<dd>Export in the JSON format expected by &quot;ncdu&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Alexandre Detiste &lt;alexandre.detiste@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2022 Alexandre Detiste &lt;alexandre.detiste@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpigs/">dpigs</a></b>(1), <b>cruft</b>(8), <b><a href="/docs/linux/man/1-ncdu/">ncdu</a></b>(1)</p>
