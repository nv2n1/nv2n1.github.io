---
title: "DBIx::DBSchema(3)"
name: "dbix-dbschema"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema/"
description: "DBIx::DBSchema – Database-independent schema objects"
---

<p>DBIx::DBSchema – Database-independent schema objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DBSchema;
  $schema = new DBIx::DBSchema @dbix_dbschema_table_objects;
  $schema = new_odbc DBIx::DBSchema $dbh;
  $schema = new_odbc DBIx::DBSchema $dsn, $user, $pass;
  $schema = new_native DBIx::DBSchema $dbh;
  $schema = new_native DBIx::DBSchema $dsn, $user, $pass;
  $schema-&gt;save("filename");
  $schema = load DBIx::DBSchema "filename" or die $DBIx::DBSchema::errstr;
  $schema-&gt;addtable($dbix_dbschema_table_object);
  @table_names = $schema-&gt;tables;
  $DBIx_DBSchema_table_object = $schema-&gt;table("table_name");
  @sql = $schema-&gt;sql($dbh);
  @sql = $schema-&gt;sql($dsn, $username, $password);
  @sql = $schema-&gt;sql($dsn); #doesn't connect to database - less reliable
  $perl_code = $schema-&gt;pretty_print;
  %hash = eval $perl_code;
  use DBI qw(:sql_types); $schema = pretty_read DBIx::DBSchema \%hash;</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::DBSchema objects are collections of DBIx::DBSchema::Table objects and represent a database schema.</p>
<p>This module implements an OO-interface to database schemas. Using this module, you can create a database schema with an OO Perl interface. You can read the schema from an existing database. You can save the schema to disk and restore it in a different process. You can write SQL CREATE statements statements for different databases from a single source. You can transform one schema to another, adding any necessary new columns, tables, indices and foreign keys.</p>
<p>Currently supported databases are MySQL, PostgreSQL and SQLite. Sybase and Oracle drivers are partially implemented. DBIx::DBSchema will attempt to use generic SQL syntax for other databases. Assistance adding support for other databases is welcomed. See DBIx::DBSchema::DBD, &quot;Driver Writer's Guide and Base Class&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>new TABLE_OBJECT, TABLE_OBJECT, ...</dt> 
<dd>Creates a new DBIx::DBSchema object.</dd> 
<dt>new_odbc DATABASE_HANDLE | DATA_SOURCE USERNAME PASSWORD [ ATTR ]</dt> 
<dd>Creates a new DBIx::DBSchema object from an existing data source, which can be specified by passing an open DBI database handle, or by passing the DBI data source name, username, and password. This uses the experimental DBI type_info method to create a schema with standard (ODBC) SQL column types that most closely correspond to any non-portable column types. Use this to import a schema that you wish to use with many different database engines. Although primary key and (unique) index information will only be read from databases with DBIx::DBSchema::DBD drivers (currently MySQL and PostgreSQL), import of column names and attributes *should* work for any database. Note that this method only uses &quot;ODBC&quot; column types; it does not require or use an ODBC driver.</dd> 
<dt>new_native DATABASE_HANDLE | DATA_SOURCE USERNAME PASSWORD [ ATTR ]</dt> 
<dd>Creates a new DBIx::DBSchema object from an existing data source, which can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password. This uses database-native methods to read the schema, and will preserve any non-portable column types. The method is only available if there is a DBIx::DBSchema::DBD for the corresponding database engine (currently, MySQL and PostgreSQL).</dd> 
<dt>load FILENAME</dt> 
<dd>Loads a DBIx::DBSchema object from a file. If there is an error, returns false and puts an error message in $DBIx::DBSchema::errstr;</dd> 
<dt>save FILENAME</dt> 
<dd>Saves a DBIx::DBSchema object to a file.</dd> 
<dt>addtable TABLE_OBJECT</dt> 
<dd>Adds the given DBIx::DBSchema::Table object to this DBIx::DBSchema.</dd> 
<dt>tables</dt> 
<dd>Returns a list of the names of all tables.</dd> 
<dt>table TABLENAME</dt> 
<dd>Returns the specified DBIx::DBSchema::Table object.</dd> 
<dt>sql [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns a list of SQL `CREATE' statements for this schema. <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and used to check the database version as well as for more reliable quoting and type mapping. Note that the database connection will be used passively, <b>not</b> to actually run the CREATE statements.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database' or `DBI:Pg:dbname=database', will use syntax specific to that database engine. Currently supported databases are MySQL and PostgreSQL.</p> <p>If not passed a data source (or handle), or if there is no driver for the specified database, will attempt to use generic SQL syntax.</p> </dd> 
<dt>sql_update_schema [ OPTIONS_HASHREF, ] PROTOTYPE_SCHEMA [ DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ] ]</dt> 
<dd>Returns a list of SQL statements to update this schema so that it is idential to the provided prototype schema, also a DBIx::DBSchema object. <p>Right now this method knows how to add new tables and alter existing tables, including indices. If specifically requested by passing an options hashref with <b>drop_tables</b> set true before all other arguments, it will also drop tables.</p> <p>See &quot;sql_alter_table&quot; in DBIx::DBSchema::Table, &quot;sql_add_column&quot; in DBIx::DBSchema::Column and &quot;sql_alter_column&quot; in DBIx::DBSchema::Column for additional specifics and limitations.</p> <p>The data source can be specified by passing an open DBI database handle, or by passing the DBI data source name, username and password.</p> <p>Although the username and password are optional, it is best to call this method with a database handle or data source including a valid username and password - a DBI connection will be opened and used to check the database version as well as for more reliable quoting and type mapping. Note that the database connection will be used passively, <b>not</b> to actually run the CREATE statements.</p> <p>If passed a DBI data source (or handle) such as `DBI:mysql:database' or `DBI:Pg:dbname=database', will use syntax specific to that database engine. Currently supported databases are MySQL and PostgreSQL.</p> <p>If not passed a data source (or handle), or if there is no driver for the specified database, will attempt to use generic SQL syntax.</p> </dd> 
<dt>update_schema [ OPTIONS_HASHREF, ] PROTOTYPE_SCHEMA, DATABASE_HANDLE | DATA_SOURCE [ USERNAME PASSWORD [ ATTR ] ]</dt> 
<dd>Same as sql_update_schema, except actually runs the SQL commands to update the schema. Throws a fatal error if any statement fails.</dd> 
<dt>pretty_print</dt> 
<dd>Returns the data in this schema as Perl source, suitable for assigning to a hash.</dd> 
<dt>pretty_read HASHREF</dt> 
<dd>This method is <b>not</b> recommended. If you need to load and save your schema to a file, see the &quot;load&quot; and &quot;save&quot; methods. <p>Creates a schema as specified by a data structure such as that created by <b>pretty_print</b> method.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p>
<p>Charles Shapiro &lt;charles.shapiro@numethods.com&gt; and Mitchell Friedman &lt;mitchell.friedman@numethods.com&gt; contributed the start of a Sybase driver.</p>
<p>Daniel Hanks &lt;hanksdc@about-inc.com&gt; contributed the Oracle driver.</p>
<p>Jesse Vincent contributed the SQLite driver and fixes to quiet down internal usage of the old API.</p>
<p>Slaven Rezic &lt;srezic@cpan.org&gt; contributed column and table dropping, Pg bugfixes and more.</p>
<p>Nathan Anderson &lt;http://1id.com/=nathan.anderson&gt; contribued updates to the SQLite and Sybase drivers.</p> <h2>CONTRIBUTIONS</h2>
<p>Contributions are welcome! I'm especially keen on any interest in the top items/projects below under BUGS.</p> <h2>REPOSITORY</h2>
<p>The code is available from our public git repository:</p>

<pre>  git clone git://git.freeside.biz/DBIx-DBSchema.git
</pre>
<p>Or on the web:</p>

<pre>  http://freeside.biz/gitweb/?p=DBIx-DBSchema.git
  Or:
  http://freeside.biz/gitlist/DBIx-DBSchema.git
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2007 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC Copyright (c) 2007-2017 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS AND TODO</h2>
<p>Multiple primary keys are not yet supported.</p>
<p>Foreign keys: need to support dropping, NOT VALID, reverse engineering w/mysql</p>
<p>Need to port and test with additional databases</p>
<p>Each DBIx::DBSchema object should have a name which corresponds to its name within the SQL database engine (DBI data source).</p>
<p>Need to support &quot;using&quot; index attribute in pretty_read and in reverse engineering</p>
<p>sql CREATE TABLE output should convert integers (i.e. use DBI qw(:sql_types);) to local types using DBI-&gt;type_info plus a hash to fudge things</p> <h3>PRETTY_ BUGS</h3>
<p>pretty_print is actually pretty ugly.</p>
<p>pretty_print isn't so good about quoting values... save/load is a much better alternative to using pretty_print/pretty_read</p>
<p>pretty_read is pretty ugly too.</p>
<p>pretty_read should *not* create and pass in old-style unique/index indices when nothing is given in the read.</p>
<p>Perhaps pretty_read should eval column types so that we can use DBI qw(:sql_types) here instead of externally.</p>
<p>perhaps we should just get rid of pretty_read entirely. pretty_print is useful for debugging, but pretty_read is pretty bunk.</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema::Table, DBIx::DBSchema::Index, DBIx::DBSchema::Column, DBIx::DBSchema::DBD, DBIx::DBSchema::DBD::mysql, DBIx::DBSchema::DBD::Pg, FS::Record, DBI</p>
