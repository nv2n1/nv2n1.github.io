---
title: "cdist-type__dog_vdi(7)"
name: "cdist-type__dog_vdi"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__dog_vdi/"
description: "cdist-type__dog_vdi – Manage Sheepdog VM images"
---

<p>cdist-type__dog_vdi – Manage Sheepdog VM images</p> <h2>DESCRIPTION</h2>
<p>The dog program is used to create images for sheepdog to be used in qemu.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>size</b></dt> 
<dd>Size of the image in &quot;dog vdi&quot; compatible units. <p>Required if state is &quot;present&quot;.</p> </dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create a 50G size image
__dog_vdi nico-privat.sky.ungleich.ch --size 50G
# Create a 50G size image (more explicit)
__dog_vdi nico-privat.sky.ungleich.ch --size 50G --state present
# Remove image
__dog_vdi nico-privat.sky.ungleich.ch --state absent
# Remove image - keeping --size is ok
__dog_vdi nico-privat.sky.ungleich.ch --size 50G --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), <b>dog</b>(8)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
