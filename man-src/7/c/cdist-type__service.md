---
title: "cdist-type__service(7)"
name: "cdist-type__service"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__service/"
description: "cdist-type__service – Run action on a system service"
---

<p>cdist-type__service – Run action on a system service</p> <h2>DESCRIPTION</h2>
<p>This type allows you to run an action against a system service.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>action</b></dt> 
<dd>Arbitrary parameter passed as action. Usually 'start', 'stop', 'reload' or 'restart'.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2>
<p>None.</p> <h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Restart nginx service.
__service nginx --action restart
# Stop postfix service.
__service postfix --action stop
</pre>
<h2>AUTHORS</h2>
<p>Timothée Floure &lt;&lt;timothee.floure@ungleich.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Timothée Floure. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
