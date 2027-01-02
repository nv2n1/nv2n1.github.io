---
title: "DBIx::DBSchema::Table(3)"
name: "dbix-dbschema-table"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-table/"
description: "DBIx::DBSchema::Table – Table objects"
---

<p>DBIx::DBSchema::Table – Table objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DBSchema::Table;
  #new style (preferred), pass a hashref of parameters
  $table = new DBIx::DBSchema::Table (
    {
      name         =&gt; "table_name",
      primary_key  =&gt; "primary_key",
      columns      =&gt; \@dbix_dbschema_column_objects,
      #deprecated# unique      =&gt; $dbix_dbschema_colgroup_unique_object,
      #deprecated# 'index'     =&gt; $dbix_dbschema_colgroup_index_object,
      indices      =&gt; \@dbix_dbschema_index_objects,
      foreign_keys =&gt; \@dbix_dbschema_foreign_key_objects,
    }
  );
  #old style (VERY deprecated)
  $table = new DBIx::DBSchema::Table (
    "table_name",
    "primary_key",
    $dbix_dbschema_colgroup_unique_object,
    $dbix_dbschema_colgroup_index_object,
    @dbix_dbschema_column_objects,
  );
  $table-&gt;addcolumn ( $dbix_dbschema_column_object );
  $table_name = $table-&gt;name;
  $table-&gt;name("table_name");
  $primary_key = $table-&gt;primary_key;
  $table-&gt;primary_key("primary_key");
  #deprecated# $dbix_dbschema_colgroup_unique_object = $table-&gt;unique;
  #deprecated# $table-&gt;unique( $dbix_dbschema__colgroup_unique_object );
  #deprecated# $dbix_dbschema_colgroup_index_object = $table-&gt;index;
  #deprecated# $table-&gt;index( $dbix_dbschema_colgroup_index_object );
  %indices = $table-&gt;indices;
  $dbix_dbschema_index_object = $indices{'index_name'};
  @all_index_names = keys %indices;
  @all_dbix_dbschema_index_objects = values %indices;
  @column_names = $table-&gt;columns;
  $dbix_dbschema_column_object = $table-&gt;column("column");
  #preferred
  @sql_statements = $table-&gt;sql_create_table( $dbh );
  @sql_statements = $table-&gt;sql_create_table( $datasrc, $username, $password );
  #possible problems
  @sql_statements = $table-&gt;sql_create_table( $datasrc );
  @sql_statements = $table-&gt;sql_create_table;</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::DBSchema::Table objects represent a single database table.</p> <h2>METHODS</h2>
<dl> 
<dt>new HASHREF</dt> 
<dd>Creates a new DBIx::DBSchema::Table object. The preferred usage is to pass a hash reference of named parameters.  <pre>  {
    name          =&gt; TABLE_NAME,
    primary_key   =&gt; PRIMARY_KEY,
    columns       =&gt; COLUMNS,
    indices       =&gt; INDICES,
    local_options =&gt; OPTIONS,
  }
    </pre> <p>TABLE_NAME is the name of the table.</p> <p>PRIMARY_KEY is the primary key (may be empty).</p> <p>COLUMNS is a reference to an array of DBIx::DBSchema::Column objects (see DBIx::DBSchema::Column).</p> <p>INDICES is a reference to an array of DBIx::DBSchema::Index objects (see DBIx::DBSchema::Index), or a hash reference of index names (keys) and DBIx::DBSchema::Index objects (values).</p> <p>FOREIGN_KEYS is a references to an array of DBIx::DBSchema::ForeignKey objects (see DBIx::DBSchema::ForeignKey).</p> <p>OPTIONS is a scalar of database-specific table options, such as &quot;WITHOUT OIDS&quot; for Pg or &quot;TYPE=InnoDB&quot; for mysql.</p> </dd> 
<dt>new_odbc DATABASE_HANDLE TABLE_NAME</dt> 
<dd>Creates a new DBIx::DBSchema::Table object from the supplied DBI database handle for the specified table. This uses the experimental DBI type_info method to create a table with standard (ODBC) SQL column types that most closely correspond to any non-portable column types. Use this to import a schema that you wish to use with many different database engines. Although primary key and (unique) index information will only be imported from databases with DBIx::DBSchema::DBD drivers (currently MySQL and PostgreSQL), import of column names and attributes *should* work for any database. <p>Note: the _odbc refers to the column types used and nothing else - you do not have to have ODBC installed or connect to the database via ODBC.</p> </dd> 
<dt>new_native DATABASE_HANDLE TABLE_NAME</dt> 
<dd>Creates a new DBIx::DBSchema::Table object from the supplied DBI database handle for the specified table. This uses database-native methods to read the schema, and will preserve any non-portable column types. The method is only available if there is a DBIx::DBSchema::DBD for the corresponding database engine (currently, MySQL and PostgreSQL).</dd> 
<dt>addcolumn COLUMN</dt> 
<dd>Adds this DBIx::DBSchema::Column object.</dd> 
<dt>delcolumn COLUMN_NAME</dt> 
<dd>Deletes this column. Returns false if no column of this name was found to remove, true otherwise.</dd> 
<dt>name [ TABLE_NAME ]</dt> 
<dd>Returns or sets the table name.</dd> 
<dt>local_options [ OPTIONS ]</dt> 
<dd>Returns or sets the database-specific table options string.</dd> 
<dt>primary_key [ PRIMARY_KEY ]</dt> 
<dd>Returns or sets the primary key.</dd> 
<dt>columns</dt> 
<dd>Returns a list consisting of the names of all columns.</dd> 
<dt>column COLUMN_NAME</dt> 
<dd>Returns the column object (see DBIx::DBSchema::Column) for the specified COLUMN_NAME.</dd> 
<dt>indices</dt> 
<dd>Returns a list of key-value pairs suitable for assigning to a hash. Keys are index names, and values are index objects (see DBIx::DBSchema::Index).</dd> 
<dt>unique_singles</dt> 
<dd>Meet exciting and unique singles using this method! <p>This method returns a list of column names that are indexed with their own, unique, non-compond (that's the &quot;single&quot; part) indices.</p> </dd> 
<dt>sql_create_table [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns a list of SQL statments to create this table. <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and the quoting and type mapping will be more reliable.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database', will use MySQL- or PostgreSQL-specific syntax. Non-standard syntax for other engines (if applicable) may also be supported in the future.</p> </dd> 
<dt>sql_add_constraints [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns a list of SQL statments to add constraints (foreign keys) to this table. <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and the quoting and type mapping will be more reliable.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database', will use MySQL- or PostgreSQL-specific syntax. Non-standard syntax for other engines (if applicable) may also be supported in the future.</p> </dd> 
<dt>sql_alter_table PROTOTYPE_TABLE, [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns a list of SQL statements to alter this table so that it is identical to the provided table, also a DBIx::DBSchema::Table object. <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and used to check the database version as well as for more reliable quoting and type mapping. Note that the database connection will be used passively, <b>not</b> to actually run the CREATE statements.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database' or `DBI:Pg:dbname=database', will use syntax specific to that database engine. Currently supported databases are MySQL and PostgreSQL.</p> <p>If not passed a data source (or handle), or if there is no driver for the specified database, will attempt to use generic SQL syntax.</p> </dd> 
<dt>sql_alter_constraints PROTOTYPE_TABLE, [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns a list of SQL statements to alter this table's constraints (foreign keys) so that they are identical to the provided table, also a DBIx::DBSchema::Table object. <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and used to check the database version as well as for more reliable quoting and type mapping. Note that the database connection will be used passively, <b>not</b> to actually run the CREATE statements.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database' or `DBI:Pg:dbname=database', will use syntax specific to that database engine. Currently supported databases are MySQL and PostgreSQL.</p> <p>If not passed a data source (or handle), or if there is no driver for the specified database, will attempt to use generic SQL syntax.</p> </dd> 
<dt>foreign_keys_sql</dt> 
 
<dt>foreign_keys</dt> 
<dd>Returns a list of foreign keys (DBIx::DBSchema::ForeignKey objects).</dd>
</dl> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p>
<p>Thanks to Mark Ethan Trostler &lt;mark@zzo.com&gt; for a patch to allow tables with no indices.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2007 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC Copyright (c) 2007-2013 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p><b>sql_create_table()</b> has database-specific foo that probably ought to be abstracted into the DBIx::DBSchema::DBD:: modules (or no? it doesn't anymore?).</p>
<p><b>sql_alter_table()</b> also has database-specific foo that ought to be abstracted into the DBIx::DBSchema::DBD:: modules.</p>
<p><b>sql_create_table()</b> may change or destroy the object's data. If you need to use the object after sql_create_table, make a copy beforehand.</p>
<p>Some of the logic in new_odbc might be better abstracted into Column.pm etc.</p>
<p>Add methods to get and set specific indices, by name? (like column COLUMN_NAME)</p>
<p>indices method should be a setter, not just a getter?</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema, DBIx::DBSchema::Column, DBI, DBIx::DBSchema::Index, DBIx::DBSchema::FoeignKey</p>
