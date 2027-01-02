---
title: "cdist-type__postgres_role(7)"
name: "cdist-type__postgres_role"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__postgres_role/"
description: "cdist-type__postgres_role – Manage postgres roles"
---

<p>cdist-type__postgres_role – Manage postgres roles</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or drop postgres roles.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><p>All other parameters map directly to the corresponding postgres createrole parameters.</p>
<p>password</p> <h2>BOOLEAN PARAMETERS</h2>
<p>All parameter map directly to the corresponding postgres createrole parameters.</p>
<p>login createdb createrole superuser inherit</p> <h2>EXAMPLES</h2> 
<pre>__postgres_role myrole
__postgres_role myrole --password 'secret'
__postgres_role admin --password 'very-secret' --superuser
__postgres_role dbcustomer --password 'bla' --createdb
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__postgres_database</b>(7)</p>
<p>postgresql documentation at: &lt;&lt;http://www.postgresql.org/docs/current/static/sql-createrole.html&gt;&gt;.</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
