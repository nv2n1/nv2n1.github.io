---
title: "Rose::DB::Registry::Entry(3)"
name: "rose-db-registry-entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-registry-entry/"
description: "Rose::DB::Registry::Entry – Data source registry entry."
---

<p>Rose::DB::Registry::Entry – Data source registry entry.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Registry::Entry;
  $entry = Rose::DB::Registry::Entry-&gt;new(
    domain   =&gt; 'production',
    type     =&gt; 'main',
    driver   =&gt; 'Pg',
    database =&gt; 'big_db',
    host     =&gt; 'dbserver.acme.com',
    username =&gt; 'dbadmin',
    password =&gt; 'prodsecret',
    server_time_zone =&gt; 'UTC');
  Rose::DB-&gt;register_db($entry);
  # ...or...
  Rose::DB-&gt;registry-&gt;add_entry($entry);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Registry::Entry&quot; objects store information about a single Rose::DB data source. See the Rose::DB documentation for more information on data sources, and the Rose::DB::Registry documentation to learn how &quot;Rose::DB::Registry::Entry&quot; objects are managed.</p>
<p>&quot;Rose::DB::Registry::Entry&quot; inherits from, and follows the conventions of, Rose::Object. See the Rose::Object documentation for more information.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a &quot;Rose::DB::Registry::Entry&quot; object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2> <h3>GENERAL</h3>
<dl> 
<dt><b>autocommit [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;AutoCommit&quot; connect option.</dd> 
<dt><b>catalog [CATALOG]</b></dt> 
<dd>Get or set the database catalog name. This setting is only relevant to databases that support the concept of catalogs.</dd> 
<dt><b>clone</b></dt> 
<dd>Returns a clone (i.e., deep copy) of the current object.</dd> 
<dt><b>connect_option NAME [, VALUE]</b></dt> 
<dd>Get or set the connect option named NAME. Returns the current value of the connect option.</dd> 
<dt><b>connect_options [HASHREF | PAIRS]</b></dt> 
<dd>Get or set the options passed in a hash reference as the fourth argument to the call to &quot;DBI-&gt;connect()&quot;. See the &quot;DBI&quot; documentation for descriptions of the various options. <p>If a reference to a hash is passed, it replaces the connect options hash. If a series of name/value pairs are passed, they are added to the connect options hash.</p> <p>Returns a reference to the hash of options in scalar context, or a list of name/value pairs in list context.</p> </dd> 
<dt><b>database [NAME]</b></dt> 
<dd>Get or set the database name.</dd> 
<dt><b>description [TEXT]</b></dt> 
<dd>A description of the data source.</dd> 
<dt><b>domain [DOMAIN]</b></dt> 
<dd>Get or set the data source domain. Note that changing the &quot;domain&quot; after a registry entry has been added to the registry has no affect on where the entry appears in the registry.</dd> 
<dt><b>driver [DRIVER]</b></dt> 
<dd>Get or set the driver name. The DRIVER argument is converted to lowercase before being set.</dd> 
<dt><b>dsn [DSN]</b></dt> 
<dd>Get or set the &quot;DBI&quot; DSN (Data Source Name). Note that an explicitly set DSN may render some other attributes inaccurate. For example, the DSN may contain a host name that is different than the object's current host() value. I recommend not setting the DSN value explicitly unless you are also willing to manually synchronize (or ignore) the corresponding object attributes.</dd> 
<dt><b>dump</b></dt> 
<dd>Returns a reference to a hash of the entry's attributes. Only those attributes with defined values are included in the hash keys. All values are deep copies.</dd> 
<dt><b>handle_error [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;HandleError&quot; connect option.</dd> 
<dt><b>host [NAME]</b></dt> 
<dd>Get or set the database server host name.</dd> 
<dt><b>password [PASS]</b></dt> 
<dd>Get or set the database password.</dd> 
<dt><b>port [NUM]</b></dt> 
<dd>Get or set the database server port number.</dd> 
<dt><b>pre_disconnect_sql [STATEMENTS]</b></dt> 
<dd>Get or set the SQL statements that will be run immediately before disconnecting from the database. STATEMENTS should be a list or reference to an array of SQL statements. Returns a reference to the array of SQL statements in scalar context, or a list of SQL statements in list context.</dd> 
<dt><b>post_connect_sql [STATEMENTS]</b></dt> 
<dd>Get or set the SQL statements that will be run immediately after connecting to the database. STATEMENTS should be a list or reference to an array of SQL statements. Returns a reference to the array of SQL statements in scalar context, or a list of SQL statements in list context.</dd> 
<dt><b>print_error [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;PrintError&quot; connect option.</dd> 
<dt><b>raise_error [VALUE]</b></dt> 
<dd>Get or set the value of the &quot;RaiseError&quot; connect option.</dd> 
<dt><b>schema [SCHEMA]</b></dt> 
<dd>Get or set the database schema name. This setting is only useful to databases that support the concept of schemas (e.g., PostgreSQL).</dd> 
<dt><b>server_time_zone [TZ]</b></dt> 
<dd>Get or set the time zone used by the database server software. TZ should be a time zone name that is understood by &quot;DateTime::TimeZone&quot;. See the &quot;DateTime::TimeZone&quot; documentation for acceptable values of TZ.</dd> 
<dt><b>type [TYPE]</b></dt> 
<dd>Get or set the data source type. Note that changing the &quot;type&quot; after a registry entry has been added to the registry has no affect on where the entry appears in the registry.</dd> 
<dt><b>username [NAME]</b></dt> 
<dd>Get or set the database username.</dd>
</dl> <h3>DRIVER-SPECIFIC ATTRIBUTES</h3>
<p><i>MySQL</i></p>
<p>These attributes should only be used with registry entries where the driver is &quot;mysql&quot;.</p>
<dl> 
<dt><b>mysql_auto_reconnect [BOOL]</b></dt> 
<dd>Get or set the mysql_auto_reconnect database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_client_found_rows [BOOL]</b></dt> 
<dd>Get or set the mysql_client_found_rows database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_compression [BOOL]</b></dt> 
<dd>Get or set the mysql_compression database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_connect_timeout [BOOL]</b></dt> 
<dd>Get or set the mysql_connect_timeout database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_embedded_groups [STRING]</b></dt> 
<dd>Get or set the mysql_embedded_groups database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_embedded_options [STRING]</b></dt> 
<dd>Get or set the mysql_embedded_options database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_enable_utf8 [BOOL]</b></dt> 
<dd>Get or set the mysql_enable_utf8 database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_enable_utf8mb4 [BOOL]</b></dt> 
<dd>Get or set the mysql_enable_utf8mb4 database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_local_infile [STRING]</b></dt> 
<dd>Get or set the mysql_local_infile database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_multi_statements [BOOL]</b></dt> 
<dd>Get or set the mysql_multi_statements database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_read_default_file [STRING]</b></dt> 
<dd>Get or set the mysql_read_default_file database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_read_default_group [STRING]</b></dt> 
<dd>Get or set the mysql_read_default_group database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_socket [STRING]</b></dt> 
<dd>Get or set the mysql_socket database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_ssl [BOOL]</b></dt> 
<dd>Get or set the mysql_ssl database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_ssl_ca_file [STRING]</b></dt> 
<dd>Get or set the mysql_ssl_ca_file database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_ssl_ca_path [STRING]</b></dt> 
<dd>Get or set the mysql_ssl_ca_path database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_ssl_cipher [STRING]</b></dt> 
<dd>Get or set the mysql_ssl_cipher database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_ssl_client_cert [STRING]</b></dt> 
<dd>Get or set the mysql_ssl_client_cert database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_ssl_client_key [STRING]</b></dt> 
<dd>Get or set the mysql_ssl_client_key database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd> 
<dt><b>mysql_use_result [BOOL]</b></dt> 
<dd>Get or set the mysql_use_result database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::mysql chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::mysql documentation to learn more about this attribute.</p> </dd>
</dl>
<p><i>PostgreSQL</i></p>
<p>These attributes should only be used with registry entries where the driver is &quot;pg&quot;.</p>
<dl> 
<dt><b>european_dates [BOOL]</b></dt> 
<dd>Get or set the boolean value that determines whether or not dates are assumed to be in european dd/mm/yyyy format. The default is to assume US mm/dd/yyyy format (because this is the default for PostgreSQL). <p>This value will be passed to DateTime::Format::Pg as the value of the &quot;european&quot; parameter in the call to the constructor new(). This DateTime::Format::Pg object is used by Rose::DB::Pg to parse and format date-related column values in methods like parse_date, format_date, etc.</p> </dd> 
<dt><b>pg_enable_utf8 [BOOL]</b></dt> 
<dd>Get or set the pg_enable_utf8 database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::Pg chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::Pg documentation to learn more about this attribute.</p> </dd> 
<dt><b>sslmode [MODE]</b></dt> 
<dd>Get or set the SSL mode of the connection. Valid values for MODE are &quot;disable&quot;, &quot;allow&quot;, &quot;prefer&quot;, and &quot;require&quot;. See the DBD::Pg documentation to learn more about this attribute.</dd>
</dl>
<p><i>SQLite</i></p>
<p>These attributes should only be used with registry entries where the driver is &quot;sqlite&quot;.</p>
<dl> 
<dt><b>auto_create [BOOL]</b></dt> 
<dd>Get or set a boolean value indicating whether or not a new SQLite database should be created if it does not already exist. Defaults to true. <p>If false, and if the specified database does not exist, then a fatal error will occur when an attempt is made to connect to the database.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
