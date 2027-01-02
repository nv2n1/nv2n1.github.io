---
title: "cdist-type__package_rubygem(7)"
name: "cdist-type__package_rubygem"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_rubygem/"
description: "cdist-type__package_rubygem – Manage rubygem packages"
---

<p>cdist-type__package_rubygem – Manage rubygem packages</p> <h2>DESCRIPTION</h2>
<p>Rubygems is the default package management system for the Ruby programming language.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure sinatra is installed
__package_rubygem sinatra --state present
# Remove package
__package_rubygem rails --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Chase Allen James &lt;&lt;nx-cdist@nu-ex.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Chase Allen James. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
