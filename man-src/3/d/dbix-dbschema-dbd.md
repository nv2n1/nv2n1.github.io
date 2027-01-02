---
title: "DBIx::DBSchema::DBD(3)"
name: "dbix-dbschema-dbd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-dbd/"
description: "DBIx::DBSchema::DBD – DBIx::DBSchema Driver Writer's Guide and Base Class"
---

<p>DBIx::DBSchema::DBD – DBIx::DBSchema Driver Writer's Guide and Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc DBIx::DBSchema::DBD
  package DBIx::DBSchema::DBD::FooBase
  use DBIx::DBSchema::DBD;
  @ISA = qw(DBIx::DBSchema::DBD);</code></pre><h2>DESCRIPTION</h2>
<p>Drivers should be named DBIx::DBSchema::DBD::DatabaseName, where DatabaseName is the same as the DBD:: driver for this database. Drivers should implement the following class methods:</p>
<dl> 
<dt>columns CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return a listref of listrefs (see perllol), each containing six elements: column name, column type, nullability, column length, column default, and a field reserved for driver-specific use.</dd> 
<dt>column CLASS DBI_DBH TABLE COLUMN</dt> 
<dd>Same as <b>columns</b> above, except return the listref for a single column. You can inherit from DBIx::DBSchema::DBD to provide this function.</dd> 
<dt>primary_key CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return the primary key for the specified table.</dd> 
<dt>unique CLASS DBI_DBH TABLE</dt> 
<dd>Deprecated method - see the <b>indices</b> method for new drivers. <p>Given an active DBI database handle, return a hashref of unique indices. The keys of the hashref are index names, and the values are arrayrefs which point a list of column names for each. See &quot;HASHES OF LISTS&quot; in perldsc and DBIx::DBSchema::Index.</p> </dd> 
<dt>index CLASS DBI_DBH TABLE</dt> 
<dd>Deprecated method - see the <b>indices</b> method for new drivers. <p>Given an active DBI database handle, return a hashref of (non-unique) indices. The keys of the hashref are index names, and the values are arrayrefs which point a list of column names for each. See &quot;HASHES OF LISTS&quot; in perldsc and DBIx::DBSchema::Index.</p> </dd> 
<dt>indices CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return a hashref of all indices, both unique and non-unique. The keys of the hashref are index names, and the values are again hashrefs with the following keys:</dd>
</dl> <dl> 
<dt>name - Index name (redundant)</dt> 
 
<dt>using - Optional index method</dt> 
 
<dt>unique - Boolean indicating whether or not this is a unique index</dt> 
 
<dt>columns - List reference of column names (or expressions)</dt> 

</dl> <p>(See FS::DBIx::DBSchema::Index)</p>
<p>New drivers are advised to implement this method, and existing drivers are advised to (eventually) provide this method instead of <b>index</b> and <b>unique</b>.</p>
<p>For backwards-compatibility with current drivers, the base DBIx::DBSchema::DBD class provides an <b>indices</b> method which uses the old <b>index</b> and <b>unique</b> methods to provide this data.</p> <dl> 
<dt>default_db_catalog</dt> 
<dd>Returns the default database catalog for the DBI table_info command. Inheriting from DBIx::DBSchema::DBD will provide the default empty string.</dd> 
<dt>default_db_schema</dt> 
<dd>Returns the default database schema for the DBI table_info command. Inheriting from DBIx::DBSchema::DBD will provide the default empty string.</dd> 
<dt>constraints CLASS DBI_DBH TABLE</dt> 
<dd>Given an active DBI database handle, return the constraints (currently, foreign keys) for the specified table, as a list of hash references. <p>Each hash reference has the following keys:</p> </dd>
</dl> <dl> 
<dt>constraint - contraint name</dt> 
 
<dt>columns - List refrence of column names</dt> 
 
<dt>table - Foreign taable name</dt> 
 
<dt>references - List reference of column names in foreign table</dt> 
 
<dt>match -</dt> 
 
<dt>on_delete -</dt> 
 
<dt>on_update -</dt> 

</dl> 
<dl> 
<dt>column_callback DBH TABLE_NAME COLUMN_OBJ</dt> 
<dd>Optional callback for driver-specific overrides to SQL column definitions. <p>Should return a hash reference, empty for no action, or with one or more of the following keys defined:</p> <p>effective_type - Optional type override used during column creation.</p> <p>explicit_null - Set true to have the column definition declare NULL columns explicitly</p> <p>effective_default - Optional default override used during column creation.</p> <p>effective_local - Optional local override used during column creation.</p> </dd> 
<dt>add_column_callback DBH TABLE_NAME COLUMN_OBJ</dt> 
<dd>Optional callback for additional SQL statments to be called when adding columns to an existing table. <p>Should return a hash reference, empty for no action, or with one or more of the following keys defined:</p> <p>effective_type - Optional type override used during column creation.</p> <p>effective_null - Optional nullability override used during column creation.</p> <p>sql_after - Array reference of SQL statements to be executed after the column is added.</p> </dd> 
<dt>alter_column_callback DBH TABLE_NAME OLD_COLUMN_OBJ NEW_COLUMN_OBJ</dt> 
<dd>Optional callback for overriding the SQL statments to be called when altering columns to an existing table. <p>Should return a hash reference, empty for no action, or with one or more of the following keys defined:</p> <p>sql_alter - Alter SQL statement(s) for changing everything about a column. Specifying this overrides processing of individual changes (type, nullability, default, etc.).</p> <p>sql_alter_type - Alter SQL statement(s) for changing type and length (there is no default).</p> <p>sql_alter_null - Alter SQL statement(s) for changing nullability to be used instead of the default.</p> </dd> 
<dt>column_value_needs_quoting COLUMN_OBJ</dt> 
<dd>Optional callback for determining if a column's default value require quoting. Returns true if it does, false otherwise.</dd>
</dl> <h2>TYPE MAPPING</h2>
<p>You can define a %typemap array for your driver to map &quot;standard&quot; data types to database-specific types. For example, the MySQL TIMESTAMP field has non-standard auto-updating semantics; the MySQL DATETIME type is what other databases and the ODBC standard call TIMESTAMP, so one of the entries in the MySQL %typemap is:</p>

<pre>  'TIMESTAMP' =&gt; 'DATETIME',
</pre>
<p>Another example is the Pg %typemap which maps the standard types BLOB and LONG VARBINARY to the Pg-specific BYTEA:</p>

<pre>  'BLOB' =&gt; 'BYTEA',
  'LONG VARBINARY' =&gt; 'BYTEA',
</pre>
<p>Make sure you use all uppercase-keys.</p> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2005 Ivan Kohler Copyright (c) 2007-2017 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>  <h2>SEE ALSO</h2>
<p>DBIx::DBSchema, DBIx::DBSchema::DBD::mysql, DBIx::DBSchema::DBD::Pg, DBIx::DBSchema::Index, DBI, DBI::DBD, perllol, &quot;HASHES OF LISTS&quot; in perldsc</p>
