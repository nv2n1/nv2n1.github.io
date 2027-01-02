---
title: "cdist-type__package_luarocks(7)"
name: "cdist-type__package_luarocks"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_luarocks/"
description: "cdist-type__package_luarocks – Manage luarocks packages"
---

<p>cdist-type__package_luarocks – Manage luarocks packages</p> <h2>DESCRIPTION</h2>
<p>LuaRocks is a deployment and management system for Lua modules.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure luasocket is installed
__package_luarocks luasocket --state present
# Remove package
__package_luarocks luasocket --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Christian G. Warden &lt;&lt;cwarden@xerus.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 SwellPath, Inc. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
