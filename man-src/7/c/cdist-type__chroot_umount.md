---
title: "cdist-type__chroot_umount(7)"
name: "cdist-type__chroot_umount"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__chroot_umount/"
description: "cdist-type__chroot_umount – unmount a chroot mounted by __chroot_mount"
---

<p>cdist-type__chroot_umount – unmount a chroot mounted by __chroot_mount</p> <h2>DESCRIPTION</h2>
<p>Undo what __chroot_mount did.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>manage-resolv-conf</b></dt> 
<dd>manage /etc/resolv.conf inside the chroot. Use the value of this parameter as the suffix to find the backup file that was saved by the __chroot_mount. This is used by the to restore the initial file content when unmounting the chroot.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre>__chroot_umount /path/to/chroot
__chroot_umount /path/to/chroot \
  --manage-resolv-conf &quot;some-known-string&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__chroot_mount</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2017 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
