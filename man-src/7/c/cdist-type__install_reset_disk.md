---
title: "cdist-type__install_reset_disk(7)"
name: "cdist-type__install_reset_disk"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_reset_disk/"
description: "cdist-type__install_reset_disk – reset a disk"
---

<p>cdist-type__install_reset_disk – reset a disk</p> <h2>DESCRIPTION</h2>
<p>Remove partition table. Remove all lvm labels. Remove mdadm superblock.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2>
<p>None</p> <h2>EXAMPLES</h2> 
<pre>__install_reset_disk /dev/sdb
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
