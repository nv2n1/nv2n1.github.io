---
title: "cdist-type__hostname(7)"
name: "cdist-type__hostname"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__hostname/"
description: "cdist-type__hostname – Set the hostname"
---

<p>cdist-type__hostname – Set the hostname</p> <h2>DESCRIPTION</h2>
<p>Sets the hostname on various operating systems.</p>
<p><b>Tip:</b> For advice on choosing a hostname, see RFC 1178 &lt;https://tools.ietf.org/html/rfc1178&gt;.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The hostname to set. Defaults to the first segment of __target_host (${__target_host%%.*})</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>changed</b></dt> 
<dd>Changed the hostname</dd>
</dl><h2>EXAMPLES</h2> 
<pre># take hostname from __target_host
__hostname
# set hostname explicitly
__hostname --name some-static-hostname
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
