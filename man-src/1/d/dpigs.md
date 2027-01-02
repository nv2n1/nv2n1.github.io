---
title: "dpigs(1)"
name: "dpigs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpigs/"
description: "dpigs – Show which installed packages occupy the most space"
---

<p>dpigs – Show which installed packages occupy the most space</p> <h2>SYNOPSIS</h2>
<pre><code>dpigs [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpigs</b> sorts the installed packages by size and outputs the largest ones. Per default dpigs displays the largest 10 packages. You can change this value by using the <b>-n</b> option (see &quot;OPTIONS&quot;). The information is taken from the dpkg status file with <b><a href="/docs/linux/man/1-grep-status/">grep-status</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--lines</b>=<i>N</i></dt> 
<dd>Display the N largest packages on the system (default 10).</dd> 
<dt><b>-s</b>, <b>--status</b>=<i>FILE</i></dt> 
<dd>Use <i>FILE</i> instead of the default dpkg status file (which is <i>/var/lib/dpkg/status</i> currently).</dd> 
<dt><b>-S</b>, <b>--source</b></dt> 
<dd>Display the largest source packages of binary packages installed on the system.</dd> 
<dt><b>-H</b>, <b>--human-readable</b></dt> 
<dd>Display package sizes in human-readable format (like ls -lh or du -h)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display some usage information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Matt Zimmerman &lt;mdz@debian.org&gt;</p>
<p>This manpage was written by Frank Lichtenheld &lt;frank@lichtenheld.de&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2001 Matt Zimmerman &lt;mdz@debian.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2>
<p><b>dpkg</b>(8), <b><a href="/docs/linux/man/1-grep-status/">grep-status</a></b>(1)</p>
