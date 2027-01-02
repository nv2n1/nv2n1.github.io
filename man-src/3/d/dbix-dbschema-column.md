---
title: "DBIx::DBSchema::Column(3)"
name: "dbix-dbschema-column"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-column/"
description: "DBIx::DBSchema::Column – Column objects"
---

<p>DBIx::DBSchema::Column – Column objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DBSchema::Column;
  #named params with a hashref (preferred)
  $column = new DBIx::DBSchema::Column ( {
    'name'    =&gt; 'column_name',
    'type'    =&gt; 'varchar'
    'null'    =&gt; 'NOT NULL',
    'length'  =&gt; 64,
    'default' =&gt; '',
    'local'   =&gt; '',
  } );
  #list
  $column = new DBIx::DBSchema::Column ( $name, $sql_type, $nullability, $length, $default, $local );
  $name = $column-&gt;name;
  $column-&gt;name( 'name' );
  $sql_type = $column-&gt;type;
  $column-&gt;type( 'sql_type' );
  $null = $column-&gt;null;
  $column-&gt;null( 'NULL' );
  $column-&gt;null( 'NOT NULL' );
  $column-&gt;null( '' );
  $length = $column-&gt;length;
  $column-&gt;length( '10' );
  $column-&gt;length( '8,2' );
  $default = $column-&gt;default;
  $column-&gt;default( 'Roo' );
  $sql_line = $column-&gt;line;
  $sql_line = $column-&gt;line($datasrc);
  $sql_add_column = $column-&gt;sql_add_column;
  $sql_add_column = $column-&gt;sql_add_column($datasrc);</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::DBSchema::Column objects represent columns in tables (see DBIx::DBSchema::Table).</p> <h2>METHODS</h2>
<dl> 
<dt>new HASHREF</dt> 
 
<dt>new [ name [ , type [ , null [ , length [ , default [ , local ] ] ] ] ] ]</dt> 
<dd>Creates a new DBIx::DBSchema::Column object. Takes a hashref of named parameters, or a list. <b>name</b> is the name of the column. <b>type</b> is the SQL data type. <b>null</b> is the nullability of the column (intrepreted using Perl's rules for truth, with one exception: `NOT NULL' is false). <b>length</b> is the SQL length of the column. <b>default</b> is the default value of the column. <b>local</b> is reserved for database-specific information. <p>Note: If you pass a scalar reference as the <b>default</b> rather than a scalar value, it will be dereferenced and quoting will be forced off. This can be used to pass SQL functions such as &quot;now()&quot; or explicit empty strings as '' as defaults.</p> </dd> 
<dt>name [ NAME ]</dt> 
<dd>Returns or sets the column name.</dd> 
<dt>type [ TYPE ]</dt> 
<dd>Returns or sets the column type.</dd> 
<dt>null [ NULL ]</dt> 
<dd>Returns or sets the column null flag (the empty string is equivalent to `NOT NULL')</dd> 
<dt>length [ LENGTH ]</dt> 
<dd>Returns or sets the column length.</dd> 
<dt>default [ LOCAL ]</dt> 
<dd>Returns or sets the default value.</dd> 
<dt>local [ LOCAL ]</dt> 
<dd>Returns or sets the database-specific field.</dd> 
<dt>table_obj [ TABLE_OBJ ]</dt> 
<dd>Returns or sets the table object (see DBIx::DBSchema::Table). Typically set internally when a column object is added to a table object.</dd> 
<dt>table_name</dt> 
<dd>Returns the table name, or the empty string if this column has not yet been assigned to a table.</dd> 
<dt>line [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns an SQL column definition. <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and the quoting and type mapping will be more reliable.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database' or `DBI:Pg:dbname=database', will use syntax specific to that database engine. Currently supported databases are MySQL and PostgreSQL. Non-standard syntax for other engines (if applicable) may also be supported in the future.</p> </dd> 
<dt>quoted_default DATABASE_HANDLE</dt> 
<dd>Returns this column's default value quoted for the database.</dd> 
<dt>sql_add_column [ DBH ]</dt> 
<dd>Returns SQL to add this column to an existing table. (To create a new table, see &quot;sql_create_table&quot; in DBIx::DBSchema::Table instead.) <p>NOTE: This interface has changed in 0.41</p> <p>Returns two listrefs. The first is a list of column alteration SQL fragments for an ALTER TABLE statement. The second is a list of full SQL statements that should be run after the ALTER TABLE statement.</p> <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and the quoting and type mapping will be more reliable.</p> <p>If passed a DBI data source (or handle) such as `DBI:Pg:dbname=database', will use PostgreSQL-specific syntax. Non-standard syntax for other engines (if applicable) may also be supported in the future.</p> </dd> 
<dt>sql_alter_column PROTOTYPE_COLUMN [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns SQL to alter this column so that it is identical to the provided prototype column, also a DBIx::DBSchema::Column object. <p>NOTE: This interface has changed in 0.41</p> <p>Returns two listrefs. The first is a list of column alteration SQL fragments for an ALTER TABLE statement. The second is a list of full SQL statements that should be run after the ALTER TABLE statement.</p> <p>Optionally, the data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>If passed a DBI data source (or handle) such as `DBI:Pg:dbname=database', will use PostgreSQL-specific syntax. Non-standard syntax for other engines (if applicable) may also be supported in the future.</p> <p>If not passed a data source (or handle), or if there is no driver for the specified database, will attempt to use generic SQL syntax.</p> </dd> 
<dt>sql_drop_column [ DBH ]</dt> 
<dd>Returns SQL to drop this column from an existing table. <p>NOTE: This interface has changed in 0.41</p> <p>Returns a list of column alteration SQL fragments for an ALTER TABLE statement.</p> <p>The optional database handle or DBI data source/username/password is not yet used.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2006 Ivan Kohler Copyright (c) 2007-2013 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>The <b>new()</b> method should warn that &quot;Old-style $class creation without named parameters is deprecated!&quot;</p>
<p>Better documentation is needed for sql_add_column</p>
<p><b>sql_alter_column()</b> has database-specific foo that should be abstracted info DBIx::DBSchema::DBD::Pg</p>
<p>nullify_default option should be documented</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema::Table, DBIx::DBSchema, DBIx::DBSchema::DBD, DBI</p>
