---
title: "cdist-type__install_mkfs(7)"
name: "cdist-type__install_mkfs"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_mkfs/"
description: "cdist-type__install_mkfs – build a linux file system"
---

<p>cdist-type__install_mkfs – build a linux file system</p> <h2>DESCRIPTION</h2>
<p>This cdist type is a wrapper for the mkfs command.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>type</b></dt> 
<dd>The filesystem type to use. Same as used with mkfs -t.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>device</b></dt> 
<dd>defaults to object_id</dd> 
<dt><b>options</b></dt> 
<dd>file system-specific options to be passed to the mkfs command</dd> 
<dt><b>blocks</b></dt> 
<dd>the number of blocks to be used for the file system</dd>
</dl><h2>EXAMPLES</h2> 
<pre># reiserfs /dev/sda5
__install_mkfs /dev/sda5 --type reiserfs
# same thing with explicit device
__install_mkfs whatever --device /dev/sda5 --type reiserfs
# jfs with journal on /dev/sda2
__install_mkfs /dev/sda1 --type jfs --options &quot;-j /dev/sda2&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
