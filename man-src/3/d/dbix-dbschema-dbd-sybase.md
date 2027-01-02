---
title: "DBIx::DBSchema::DBD::Sybase(3)"
name: "dbix-dbschema-dbd-sybase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-dbd-sybase/"
description: "DBIx::DBSchema::DBD::Sybase – Sybase database driver for DBIx::DBSchema"
---

<p>DBIx::DBSchema::DBD::Sybase – Sybase database driver for DBIx::DBSchema</p> <h2>SYNOPSIS</h2>
<pre><code>use DBI; use DBIx::DBSchema;
$dbh = DBI-&gt;connect('dbi:Sybase:dbname=database', 'user', 'pass'); $schema = new_native DBIx::DBSchema $dbh;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a Sybase driver for DBIx::DBSchema.</p> <h2>AUTHOR</h2>
<p>Charles Shapiro &lt;charles.shapiro@numethods.com&gt; (courtesy of Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;)</p>
<p>Mitchell Friedman &lt;mitchell.friedman@numethods.com&gt;</p>
<p>Bernd Dulfer &lt;bernd@widd.de&gt;</p>
<p>Nathan Anderson &lt;http://1id.com/=nathan.anderson&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Charles Shapiro, Mitchell J. Friedman Copyright (c) 2001 nuMethods LLC. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Yes.</p>
<p>The <b>primary_key</b> method does not yet work.</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema, DBIx::DBSchema::DBD, DBI, DBI::DBD</p>
