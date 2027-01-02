---
title: "cdist-type__daemontools(7)"
name: "cdist-type__daemontools"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__daemontools/"
description: "cdist-type__daemontools – Install daemontools"
---

<p>cdist-type__daemontools – Install daemontools</p> <h2>DESCRIPTION</h2>
<p>Install djb daemontools and (optionally) an init script.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>from-package</b></dt> 
<dd>Package to install. Must be compatible with the original daemontools. Example: daemontools-encore. Default: daemontools.</dd> 
<dt><b>servicedir</b></dt> 
<dd>Directory to scan for services. Default: <i>/service</i></dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>install-init-script</b></dt> 
<dd>Add an init script and set it to start on boot.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__daemontools --from-package daemontools-encore  # if you prefer
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__daemontools_service</b>(7)</p> <h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila--@--ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
