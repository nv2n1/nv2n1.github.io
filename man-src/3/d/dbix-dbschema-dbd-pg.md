---
title: "DBIx::DBSchema::DBD::Pg(3)"
name: "dbix-dbschema-dbd-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-dbd-pg/"
description: "DBIx::DBSchema::DBD::Pg – PostgreSQL native driver for DBIx::DBSchema"
---

<p>DBIx::DBSchema::DBD::Pg – PostgreSQL native driver for DBIx::DBSchema</p> <h2>SYNOPSIS</h2>
<pre><code>use DBI; use DBIx::DBSchema;
$dbh = DBI-&gt;connect('dbi:Pg:dbname=database', 'user', 'pass'); $schema = new_native DBIx::DBSchema $dbh;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a PostgreSQL-native driver for DBIx::DBSchema.</p> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC Copyright (c) 2009-2013 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>columns doesn't return column default information.</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema, DBIx::DBSchema::DBD, DBI, DBI::DBD</p>
