---
title: "cdist-type__group(7)"
name: "cdist-type__group"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__group/"
description: "cdist-type__group – Manage groups"
---

<p>cdist-type__group – Manage groups</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or modify groups on the target.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>absent or present, defaults to present</dd> 
<dt><b>gid</b></dt> 
<dd>see <a href="/docs/linux/man/8-groupmod/">groupmod</a>(8)</dd> 
<dt><b>password</b></dt> 
<dd>see above</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>system</b></dt> 
<dd>see <a href="/docs/linux/man/8-groupadd/">groupadd</a>(8), apply only on group creation</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>mod</b></dt> 
<dd>group is modified</dd> 
<dt><b>add</b></dt> 
<dd>New group added</dd> 
<dt><b>remove</b></dt> 
<dd>group is removed</dd> 
<dt><b>change &lt;property&gt; &lt;new_value&gt; &lt;current_value&gt;</b></dt> 
<dd>Changed group property from current_value to new_value</dd> 
<dt><b>set &lt;property&gt; &lt;new_value&gt;</b></dt> 
<dd>set property to new value, property was not set before</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create a group 'foobar' with operating system default settings
__group foobar
# Remove the 'foobar' group
__group foobar --state absent
# Create a system group 'myservice' with operating system default settings
__group myservice --system
# Same but with a specific gid
__group foobar --gid 1234
# Same but with a gid and password
__group foobar --gid 1234 --password 'crypted-password-string'
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
