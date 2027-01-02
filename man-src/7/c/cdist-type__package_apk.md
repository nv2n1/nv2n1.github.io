---
title: "cdist-type__package_apk(7)"
name: "cdist-type__package_apk"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_apk/"
description: "cdist-type__package_akp – Manage packages with akp"
---

<p>cdist-type__package_akp – Manage packages with akp</p> <h2>DESCRIPTION</h2>
<p>apk is usually used on Alpine to manage packages.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure zsh in installed
__package_apk zsh --state present
# Remove package
__package_apk apache2 --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
