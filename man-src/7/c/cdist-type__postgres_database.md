---
title: "cdist-type__postgres_database(7)"
name: "cdist-type__postgres_database"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__postgres_database/"
description: "cdist-type__postgres_database – Create/drop postgres databases"
---

<p>cdist-type__postgres_database – Create/drop postgres databases</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or drop postgres databases.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either 'present' or 'absent', defaults to 'present'.</dd> 
<dt><b>owner</b></dt> 
<dd>Specifies the database user who will own the new database.</dd> 
<dt><b>encoding</b></dt> 
<dd>Specifies the character encoding scheme to be used in this database.</dd> 
<dt><b>lc-collate</b></dt> 
<dd>Specifies the LC_COLLATE setting to be used in this database.</dd> 
<dt><b>lc-ctype</b></dt> 
<dd>Specifies the LC_CTYPE setting to be used in this database.</dd> 
<dt><b>template</b></dt> 
<dd>Specifies the template database from which to build this database.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__postgres_database mydbname --owner mydbusername
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__postgres_role</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
