---
title: "cdist-type__install_generate_fstab(7)"
name: "cdist-type__install_generate_fstab"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_generate_fstab/"
description: "cdist-type__install_generate_fstab – generate /etc/fstab during installation"
---

<p>cdist-type__install_generate_fstab – generate /etc/fstab during installation</p> <h2>DESCRIPTION</h2>
<p>Generates a /etc/fstab file from information retrieved from __install_mount definitions.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>destination</b></dt> 
<dd>The path where to store the generated fstab file. Note that this is a path on the server, where cdist is running, not the target host.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2>
<p>None</p> <h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>uuid</b></dt> 
<dd>use UUID instead of device in fstab</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_generate_fstab --destination /path/where/you/want/fstab
__install_generate_fstab --uuid --destination /path/where/you/want/fstab
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
