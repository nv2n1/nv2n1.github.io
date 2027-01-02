---
title: "DBIx::DBSchema::DBD::Oracle(3)"
name: "dbix-dbschema-dbd-oracle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-dbd-oracle/"
description: "DBIx::DBSchema::DBD::Oracle – Oracle native driver for DBIx::DBSchema"
---

<p>DBIx::DBSchema::DBD::Oracle – Oracle native driver for DBIx::DBSchema</p> <h2>SYNOPSIS</h2>
<pre><code>use DBI; use DBIx::DBSchema;
$dbh = DBI-&gt;connect('dbi:Oracle:tns_service_name', 'user','pass'); $schema = new_native DBIx::DBSchema $dbh;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a Oracle-native driver for DBIx::DBSchema.</p> <h2>AUTHOR</h2>
<p>Daniel Hanks &lt;hanksdc@about-inc.com&gt;</p>
