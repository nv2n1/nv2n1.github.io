---
title: "cdist-type__issue(7)"
name: "cdist-type__issue"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__issue/"
description: "cdist-type__issue – Manage issue"
---

<p>cdist-type__issue – Manage issue</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to easily setup /etc/issue.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>If supplied, use this file as /etc/issue instead of default.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__issue
# When called from another type
__issue --source &quot;$__type/files/myfancyissue&quot;
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
