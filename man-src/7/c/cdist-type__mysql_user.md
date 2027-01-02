---
title: "cdist-type__mysql_user(7)"
name: "cdist-type__mysql_user"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__mysql_user/"
description: "cdist-type__mysql_user – Manage a MySQL user"
---

<p>cdist-type__mysql_user – Manage a MySQL user</p> <h2>DESCRIPTION</h2>
<p>Create MySQL user or change password for the user.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>Name of user. Defaults to object id.</dd> 
<dt><b>host</b></dt> 
<dd>Host of user. Defaults to localhost.</dd> 
<dt><b>password</b></dt> 
<dd>Password of user.</dd> 
<dt><b>state</b></dt> 
<dd>Defaults to present.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__mysql_user user --password secret
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
