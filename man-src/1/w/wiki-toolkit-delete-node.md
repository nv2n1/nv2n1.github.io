---
title: "wiki-toolkit-delete-node(1)"
name: "wiki-toolkit-delete-node"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wiki-toolkit-delete-node/"
description: "wiki-toolkit-delete-node – Delete a node stored in a Wiki::Toolkit instance."
---

<p>wiki-toolkit-delete-node – Delete a node stored in a Wiki::Toolkit instance.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Delete a node in a Wiki::Toolkit instance
  wiki-toolkit-delete-node --type postgres
           --name mywiki \
           --user wiki  \
           --pass wiki \
           --host 'db.example.com' \
           --port 1234 \
           --nodename MyNodeName 
  wiki-toolkit-delete-node --type postgres
           --name mywiki \
           --user wiki  \
           --pass wiki \
           --host 'db.example.com' \
           --port 1234 \
           --id 2 \
           --version 7</code></pre><h2>DESCRIPTION</h2>
<p>Takes four mandatory arguments:</p>
<dl> 
<dt>type</dt> 
<dd>The database type. Should be one of 'postgres', 'mysql' and 'sqlite'.</dd> 
<dt>name</dt> 
<dd>The database name.</dd> 
<dt>nodename</dt> 
<dd>The name of the node to be deleted.</dd> 
<dt>id</dt> 
<dd>The id of the node to be deleted</dd>
</dl>
<p>four optional arguments:</p>
<dl> 
<dt>user</dt> 
<dd>The user that connects to the database. It must have permission to create and drop tables in the database.</dd> 
<dt>pass</dt> 
<dd>The user's database password.</dd> 
<dt>host</dt> 
<dd>The hostname of the machine the database server is running on (omit for local databases).</dd> 
<dt>port</dt> 
<dd>The port number that the database server is expecting connections to.</dd> 
<dt>version</dt> 
<dd>The version number of the node to delete</dd>
</dl> <h2>AUTHOR</h2>
<p>Nick Burch</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2006 Nick Burch.  All Rights Reserved.
</pre>
<p>This code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p>
