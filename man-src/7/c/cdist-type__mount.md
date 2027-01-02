---
title: "cdist-type__mount(7)"
name: "cdist-type__mount"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__mount/"
description: "cdit-type__mount – Manage filesystem mounts"
---

<p>cdit-type__mount – Manage filesystem mounts</p> <h2>DESCRIPTION</h2>
<p>Manage filesystem mounts either via /etc/fstab or manually.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>device</b></dt> 
<dd>device to mount at path, defaults to 'none'. see <a href="/docs/linux/man/8-mount/">mount</a>(8)</dd> 
<dt><b>dump</b></dt> 
<dd>value for the dump field in fstab. see <a href="/docs/linux/man/5-fstab/">fstab</a>(5) defaults to 0. <p>This parameter is ignored, if the nofstab parameter is given.</p> </dd> 
<dt><b>options</b></dt> 
<dd>comma separated string of options, see <a href="/docs/linux/man/8-mount/">mount</a>(8)</dd> 
<dt><b>pass</b></dt> 
<dd>value for the pass field in fstab. see <a href="/docs/linux/man/5-fstab/">fstab</a>(5) defaults to 0. <p>This parameter is ignored, if the nofstab parameter is given.</p> </dd> 
<dt><b>path</b></dt> 
<dd>mount point where to mount the device, see <a href="/docs/linux/man/8-mount/">mount</a>(8). Defaults to __object_id</dd> 
<dt><b>state</b></dt> 
<dd>either present or absent. Defaults to present.</dd> 
<dt><b>type</b></dt> 
<dd>vfstype, see <a href="/docs/linux/man/8-mount/">mount</a>(8)</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>nofstab</b></dt> 
<dd>do not manage an entry in /etc/fstab</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__mount /some/dir \
   --device /dev/sdc3 \
   --type xfs \
   --options &quot;defaults,ro&quot;
   --dump 0 \
   --pass 1
__mount /var/lib/one \
   --device mfsmount \
   --type fuse \
   --options &quot;mfsmaster=mfsmaster.domain.tld,mfssubfolder=/one,nonempty,_netdev&quot;
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
