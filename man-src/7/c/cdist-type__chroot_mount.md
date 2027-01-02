---
title: "cdist-type__chroot_mount(7)"
name: "cdist-type__chroot_mount"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__chroot_mount/"
description: "cdist-type__chroot_mount – mount a chroot"
---

<p>cdist-type__chroot_mount – mount a chroot</p> <h2>DESCRIPTION</h2>
<p>Mount and prepare a chroot for running commands within it.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>manage-resolv-conf</b></dt> 
<dd>manage /etc/resolv.conf inside the chroot. Use the value of this parameter as the suffix to save a copy of the current /etc/resolv.conf to /etc/resolv.conf.$suffix. This is used by the __chroot_umount type to restore the initial file content when unmounting the chroot.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre>__chroot_mount /path/to/chroot
__chroot_mount /path/to/chroot \
  --manage-resolv-conf &quot;some-known-string&quot;
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2017 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
