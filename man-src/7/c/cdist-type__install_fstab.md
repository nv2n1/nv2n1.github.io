---
title: "cdist-type__install_fstab(7)"
name: "cdist-type__install_fstab"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_fstab/"
description: "cdist-type__install_fstab – generate /etc/fstab during installation"
---

<p>cdist-type__install_fstab – generate /etc/fstab during installation</p> <h2>DESCRIPTION</h2>
<p>Uses __install_generate_fstab to generate a /etc/fstab file and uploads it to the target machine at ${prefix}/etc/fstab.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>prefix</b></dt> 
<dd>The prefix under which to generate the /etc/fstab file. Defaults to /target.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_fstab
__install_fstab --prefix /mnt/target
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__install_generate_fstab</b>(7), <b>cdist-type__install_mount</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
