---
title: "cdist-type__user_groups(7)"
name: "cdist-type__user_groups"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__user_groups/"
description: "cdist-type__user_groups – Manage user groups"
---

<p>cdist-type__user_groups – Manage user groups</p> <h2>DESCRIPTION</h2>
<p>Adds or removes a user from one or more groups.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>group</b></dt> 
<dd>the group to which this user should be added or removed. Can be specified multiple times.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>user</b></dt> 
<dd>the name of the user. Defaults to object_id</dd> 
<dt><b>state</b></dt> 
<dd>absent or present. Defaults to present.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__user_groups nginx --group webuser1 --group webuser2
# remove user nginx from groups webuser2
__user_groups nginx-webuser2 --user nginx \
   --group webuser2 --state absent
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
