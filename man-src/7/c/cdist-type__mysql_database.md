---
title: "cdist-type__mysql_database(7)"
name: "cdist-type__mysql_database"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__mysql_database/"
description: "cdist-type__mysql_database – Manage a MySQL database"
---

<p>cdist-type__mysql_database – Manage a MySQL database</p> <h2>DESCRIPTION</h2>
<p>Create MySQL database and optionally user with all privileges.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>Name of database. Defaults to object id.</dd> 
<dt><b>user</b></dt> 
<dd>Create user and give all privileges to database.</dd> 
<dt><b>password</b></dt> 
<dd>Password for user.</dd> 
<dt><b>state</b></dt> 
<dd>Defaults to present. If absent and user is also set, both will be removed (with privileges).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># just create database
__mysql_database foo
# create database with respective user with all privileges to database
__mysql_database bar \
    --user name \
    --password secret
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
