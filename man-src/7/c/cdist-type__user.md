---
title: "cdist-type__user(7)"
name: "cdist-type__user"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__user/"
description: "cdist-type__user – Manage users"
---

<p>cdist-type__user – Manage users</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or modify users on the target.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>absent or present, defaults to present</dd> 
<dt><b>comment</b></dt> 
<dd>see <a href="/docs/linux/man/8-usermod/">usermod</a>(8)</dd> 
<dt><b>home</b></dt> 
<dd>see above</dd> 
<dt><b>gid</b></dt> 
<dd>see above</dd> 
<dt><b>password</b></dt> 
<dd>see above</dd> 
<dt><b>shell</b></dt> 
<dd>see above</dd> 
<dt><b>uid</b></dt> 
<dd>see above</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>system</b></dt> 
<dd>see <a href="/docs/linux/man/8-useradd/">useradd</a>(8), apply only on user create</dd> 
<dt><b>create-home</b></dt> 
<dd>see <a href="/docs/linux/man/8-useradd/">useradd</a>(8), apply only on user create</dd> 
<dt><b>remove-home</b></dt> 
<dd>see <a href="/docs/linux/man/8-userdel/">userdel</a>(8), apply only on user delete</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>mod</b></dt> 
<dd>User is modified</dd> 
<dt><b>add</b></dt> 
<dd>New user added</dd> 
<dt><b>userdel -r</b></dt> 
<dd>If user was deleted with homedir</dd> 
<dt><b>userdel</b></dt> 
<dd>If user was deleted (keeping homedir)</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create user account for foobar with operating system default settings
__user foobar
# Same but with a different shell
__user foobar --shell /bin/zsh
# Same but for a system account
__user foobar --system
# Set explicit uid and home
__user foobar --uid 1001 --shell /bin/zsh --home /home/foobar
# Drop user if exists
__user foobar --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>pw</b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
