---
title: "cdist-type__install_umount(7)"
name: "cdist-type__install_umount"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_umount/"
description: "cdist-type__install_umount – umount target directory"
---

<p>cdist-type__install_umount – umount target directory</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to recursively umount the given target directory.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>target</b></dt> 
<dd>the mount point to umount. Defaults to object_id</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_umount /target
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
