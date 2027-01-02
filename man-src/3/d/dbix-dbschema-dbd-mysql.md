---
title: "DBIx::DBSchema::DBD::mysql(3)"
name: "dbix-dbschema-dbd-mysql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-dbd-mysql/"
description: "DBIx::DBSchema::DBD::mysql – MySQL native driver for DBIx::DBSchema"
---

<p>DBIx::DBSchema::DBD::mysql – MySQL native driver for DBIx::DBSchema</p> <h2>SYNOPSIS</h2>
<pre><code>use DBI; use DBIx::DBSchema;
$dbh = DBI-&gt;connect('dbi:mysql:database', 'user', 'pass'); $schema = new_native DBIx::DBSchema $dbh;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a MySQL-native driver for DBIx::DBSchema.</p> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC Copyright (c) 2007-2013 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>  <h2>SEE ALSO</h2>
<p>DBIx::DBSchema, DBIx::DBSchema::DBD, DBI, DBI::DBD</p>
