---
title: "cdist-type__qemu_img(7)"
name: "cdist-type__qemu_img"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__qemu_img/"
description: "cdist-type__qemu_img – Manage VM disk images"
---

<p>cdist-type__qemu_img – Manage VM disk images</p> <h2>DESCRIPTION</h2>
<p>The qemu-img program is used to create qemu images for qemu and (qemu-)kvm.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>size</b></dt> 
<dd>Size of the image in qemu-img compatible units. <p>Required if state is &quot;present&quot;.</p> </dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create a 50G size image
__qemu_img /home/services/kvm/vm/myvmname/system-disk --size 50G
# Remove image
__qemu_img /home/services/kvm/vm/myoldvm/system-disk --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2014 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
