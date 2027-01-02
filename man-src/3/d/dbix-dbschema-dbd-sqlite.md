---
title: "DBIx::DBSchema::DBD::SQLite(3)"
name: "dbix-dbschema-dbd-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-dbd-sqlite/"
description: "DBIx::DBSchema::DBD::SQLite – SQLite native driver for DBIx::DBSchema"
---

<p>DBIx::DBSchema::DBD::SQLite – SQLite native driver for DBIx::DBSchema</p> <h2>SYNOPSIS</h2>
<pre><code>use DBI; use DBIx::DBSchema;
$dbh = DBI-&gt;connect('dbi:SQLite:tns_service_name', 'user','pass'); $schema = new_native DBIx::DBSchema $dbh;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a SQLite-native driver for DBIx::DBSchema.</p> <h2>AUTHORS</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt;</p>
<p>Nathan Anderson &lt;http://1id.com/=nathan.anderson&gt;</p> <h2>API</h2>
<dl> 
<dt>columns CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return a listref of listrefs (see perllol), each containing six elements: column name, column type, nullability, column length, column default, and a field reserved for driver-specific use (which for sqlite is whether this col is a primary key)</dd> 
<dt>primary_key CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return the primary key for the specified table.</dd> 
<dt>unique CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return a hashref of unique indices. The keys of the hashref are index names, and the values are arrayrefs which point a list of column names for each. See &quot;HASHES OF LISTS&quot; in perldsc and DBIx::DBSchema::ColGroup.</dd> 
<dt>index CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return a hashref of (non-unique) indices. The keys of the hashref are index names, and the values are arrayrefs which point a list of column names for each. See &quot;HASHES OF LISTS&quot; in perldsc and DBIx::DBSchema::ColGroup.</dd>
</dl>
