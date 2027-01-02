---
title: "cdist-type__apt_mark(7)"
name: "cdist-type__apt_mark"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_mark/"
description: "cdist-type__apt_mark – set package state as 'hold' or 'unhold'"
---

<p>cdist-type__apt_mark – set package state as 'hold' or 'unhold'</p> <h2>DESCRIPTION</h2>
<p>See <a href="/docs/linux/man/8-apt-mark/">apt-mark</a>(8) for details.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;hold&quot; or &quot;unhold&quot;.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># hold package
__apt_mark quagga --state hold
# unhold package
__apt_mark quagga --state unhold
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;&lt;cdist--@--kvlt.ee&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
