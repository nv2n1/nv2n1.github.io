---
title: "cdist-type__install_config(7)"
name: "cdist-type__install_config"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_config/"
description: "cdist-type__install_config – run cdist config as part of the installation"
---

<p>cdist-type__install_config – run cdist config as part of the installation</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to run cdist config as part of the installation. It does this by using a custom __remote_{copy,exec} prefix which runs cdist config against the /target chroot on the remote host.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>chroot</b></dt> 
<dd>where to chroot before running grub-install. Defaults to /target.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_config
__install_config --chroot /mnt/somewhere
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
