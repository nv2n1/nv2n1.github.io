---
title: "wiki-toolkit-setupdb(1)"
name: "wiki-toolkit-setupdb"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wiki-toolkit-setupdb/"
description: "wiki-toolkit-setupdb – Set up a database storage backend for Wiki::Toolkit."
---

<p>wiki-toolkit-setupdb – Set up a database storage backend for Wiki::Toolkit.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Set up or update the storage backend, leaving any existing data
  # intact. Useful for upgrading from old versions of Wiki::Toolkit to
  # newer ones with more backend features.
  wiki-toolkit-setupdb --type postgres
                       --name mywiki \
                       --user wiki  \
                       --pass wiki \
                       --host 'db.example.com'
  # Clear out any existing data and set up a fresh backend from scratch.
  wiki-toolkit-setupdb --type postgres
                       --name mywiki \
                       --user wiki  \
                       --pass wiki  \
                       --force-preclear</code></pre><h2>DESCRIPTION</h2>
<p>Takes three mandatory arguments:</p>
<dl> 
<dt>type</dt> 
<dd>The database type. Should be one of 'postgres', 'mysql' and 'sqlite'.</dd> 
<dt>name</dt> 
<dd>The database name.</dd> 
<dt>user</dt> 
<dd>The user that connects to the database. It must have permission to create and drop tables in the database.</dd>
</dl>
<p>two optional arguments:</p>
<dl> 
<dt>pass</dt> 
<dd>The user's database password.</dd> 
<dt>host</dt> 
<dd>The hostname of the machine the database server is running on (omit for local databases).</dd>
</dl>
<p>and one optional flag:</p>
<dl> 
<dt>force-preclear</dt> 
<dd>By default, this script will leave any existing data alone. To force that to be cleared out first, pass the &quot;--force-preclear&quot; flag.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2003 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p>
