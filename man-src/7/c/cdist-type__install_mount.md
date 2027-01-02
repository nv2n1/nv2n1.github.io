---
title: "cdist-type__install_mount(7)"
name: "cdist-type__install_mount"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_mount/"
description: "cdist-type__install_mount – mount filesystems in the installer"
---

<p>cdist-type__install_mount – mount filesystems in the installer</p> <h2>DESCRIPTION</h2>
<p>Mounts filesystems in the installer. Collects data to generate /etc/fstab.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>device</b></dt> 
<dd>the device to mount</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>dir</b></dt> 
<dd>where to mount device. Defaults to object_id.</dd> 
<dt><b>options</b></dt> 
<dd>mount options passed to <a href="/docs/linux/man/8-mount/">mount</a>(8) and used in /etc/fstab</dd> 
<dt><b>type</b></dt> 
<dd>filesystem type passed to <a href="/docs/linux/man/8-mount/">mount</a>(8) and used in /etc/fstab. If type is swap, 'dir' is ignored. Defaults to the filesystem used in __install_mkfs for the same 'device'.</dd> 
<dt><b>prefix</b></dt> 
<dd>the prefix to prepend to 'dir' when mounting in the installer. Defaults to /target.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_mount slash --dir / --device /dev/sda5 --options noatime
require=&quot;__install_mount/slash&quot; __install_mount /boot --device /dev/sda1
__install_mount swap --device /dev/sda2 --type swap
require=&quot;__install_mount/slash&quot; __install_mount /tmp --device tmpfs --type tmpfs
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__install_mkfs</b>(7), <b>cdist-type__install_mount_apply</b> (7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
