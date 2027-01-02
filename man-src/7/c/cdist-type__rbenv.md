---
title: "cdist-type__rbenv(7)"
name: "cdist-type__rbenv"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__rbenv/"
description: "cdist-type__rbenv – Manage rbenv installation"
---

<p>cdist-type__rbenv – Manage rbenv installation</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage rbenv installations. It also installs ruby-build.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>owner</b></dt> 
<dd>Which user should own the rbenv installation, defaults to root</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install rbenv including ruby-build for nico
__rbenv /home/nico
# Install rbenv including ruby-build for nico
__rbenv /home/nico --owner nico
# Bastian does not need rbenv anymore, he began to code C99
__rbenv /home/bastian --state absent
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2014 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
