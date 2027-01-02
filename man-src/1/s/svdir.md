---
title: "svdir(1)"
name: "svdir"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svdir/"
description: "svdir – Find daemontools service directory"
---

<p>svdir – Find daemontools service directory</p> <h2>SYNOPSIS</h2>
<pre><code>svdir [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Find daemontools service directory</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd>
</dl>
<p>This utility tries to find the daemontools service directory and print it to stdout. It first checks the current directory of a running svscan process and then it checks some default locations like <i>/var/lib/svscan</i> and <i>/service</i>. It returns 0 if it have found the location and 1 if not.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Klaus Reimer &lt;k@ailis.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2011 by Klaus Reimer <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
