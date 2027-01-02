---
title: "cdist-type__mysql_privileges(7)"
name: "cdist-type__mysql_privileges"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__mysql_privileges/"
description: "cdist-type__mysql_privileges – Manage MySQL privileges"
---

<p>cdist-type__mysql_privileges – Manage MySQL privileges</p> <h2>DESCRIPTION</h2>
<p>Grant and revoke privileges of MySQL user.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>database</b></dt> 
<dd>Name of database.</dd> 
<dt><b>user</b></dt> 
<dd>Name of user.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>privileges</b></dt> 
<dd>Defaults to &quot;all&quot;.</dd> 
<dt><b>table</b></dt> 
<dd>Defaults to &quot;*&quot;.</dd> 
<dt><b>host</b></dt> 
<dd>Defaults to localhost.</dd> 
<dt><b>state</b></dt> 
<dd>&quot;present&quot; grants and &quot;absent&quot; revokes. Defaults to present.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__mysql_privileges user-to-db --database db --user user
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
