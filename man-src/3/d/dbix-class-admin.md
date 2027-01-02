---
title: "DBIx::Class::Admin(3)"
name: "dbix-class-admin"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-admin/"
description: "DBIx::Class::Admin – Administration object for schemas"
---

<p>DBIx::Class::Admin – Administration object for schemas</p> <h2>SYNOPSIS</h2>
<pre><code>  $ dbicadmin --help
  $ dbicadmin --schema=MyApp::Schema \
    --connect='["dbi:SQLite:my.db", "", ""]' \
    --deploy
  $ dbicadmin --schema=MyApp::Schema --class=Employee \
    --connect='["dbi:SQLite:my.db", "", ""]' \
    --op=update --set='{ "name": "New_Employee" }'
  use DBIx::Class::Admin;
  # ddl manipulation
  my $admin = DBIx::Class::Admin-&gt;new(
    schema_class=&gt; 'MY::Schema',
    sql_dir=&gt; $sql_dir,
    connect_info =&gt; { dsn =&gt; $dsn, user =&gt; $user, password =&gt; $pass },
  );
  # create SQLite sql
  $admin-&gt;create('SQLite');
  # create SQL diff for an upgrade
  $admin-&gt;create('SQLite', {} , "1.0");
  # upgrade a database
  $admin-&gt;upgrade();
  # install a version for an unversioned schema
  $admin-&gt;install("3.0");</code></pre><h2>REQUIREMENTS</h2>
<p>The Admin interface has additional requirements not currently part of DBIx::Class. See DBIx::Class::Optional::Dependencies for more details.</p> <h2>ATTRIBUTES</h2> <h3>schema_class</h3>
<p>the class of the schema to load</p> <h3>schema</h3>
<p>A pre-connected schema object can be provided for manipulation</p> <h3>resultset</h3>
<p>a resultset from the schema to operate on</p> <h3>where</h3>
<p>a hash ref or json string to be used for identifying data to manipulate</p> <h3>set</h3>
<p>a hash ref or json string to be used for inserting or updating data</p> <h3>attrs</h3>
<p>a hash ref or json string to be used for passing additional info to the -&gt;search call</p> <h3>connect_info</h3>
<p>connect_info the arguments to provide to the connect call of the schema_class</p> <h3>config_file</h3>
<p>config_file provide a config_file to read connect_info from, if this is provided config_stanze should also be provided to locate where the connect_info is in the config The config file should be in a format readable by Config::Any.</p> <h3>config_stanza</h3>
<p>config_stanza for use with config_file should be a '::' delimited 'path' to the connection information designed for use with catalyst config files</p> <h3>config</h3>
<p>Instead of loading from a file the configuration can be provided directly as a hash ref. Please note config_stanza will still be required.</p> <h3>sql_dir</h3>
<p>The location where sql ddl files should be created or found for an upgrade.</p> <h3>sql_type</h3>
<p>The type of sql dialect to use for creating sql files from schema</p> <h3>version</h3>
<p>Used for install, the version which will be 'installed' in the schema</p> <h3>preversion</h3>
<p>Previous version of the schema to create an upgrade diff for, the full sql for that version of the sql must be in the sql_dir</p> <h3>force</h3>
<p>Try and force certain operations.</p> <h3>quiet</h3>
<p>Be less verbose about actions</p> <h3>trace</h3>
<p>Toggle DBIx::Class debug output</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>Arguments: $sqlt_type, \%sqlt_args, $preversion</dt> 

</dl>
<p>&quot;create&quot; will generate sql for the supplied schema_class in sql_dir. The flavour of sql to generate can be controlled by supplying a sqlt_type which should be a SQL::Translator name.</p>
<p>Arguments for SQL::Translator can be supplied in the sqlt_args hashref.</p>
<p>Optional preversion can be supplied to generate a diff to be used by upgrade.</p> <h3>upgrade</h3>
<dl> 
<dt>Arguments: &lt;none&gt;</dt> 

</dl>
<p>upgrade will attempt to upgrade the connected database to the same version as the schema_class. <b>MAKE SURE YOU BACKUP YOUR DB FIRST</b></p> <h3>install</h3>
<dl> 
<dt>Arguments: $version</dt> 

</dl>
<p>install is here to help when you want to move to DBIx::Class::Schema::Versioned and have an existing database. install will take a version and add the version tracking tables and 'install' the version. No further ddl modification takes place. Setting the force attribute to a true value will allow overriding of already versioned databases.</p> <h3>deploy</h3>
<dl> 
<dt>Arguments: $args</dt> 

</dl>
<p>deploy will create the schema at the connected database. $args are passed straight to &quot;deploy&quot; in DBIx::Class::Schema.</p> <h3>insert</h3>
<dl> 
<dt>Arguments: $rs, $set</dt> 

</dl>
<p>insert takes the name of a resultset from the schema_class and a hashref of data to insert into that resultset</p> <h3>update</h3>
<dl> 
<dt>Arguments: $rs, $set, $where</dt> 

</dl>
<p>update takes the name of a resultset from the schema_class, a hashref of data to update and a where hash used to form the search for the rows to update.</p> <h3>delete</h3>
<dl> 
<dt>Arguments: $rs, $where, $attrs</dt> 

</dl>
<p>delete takes the name of a resultset from the schema_class, a where hashref and a attrs to pass to -&gt;search. The found data is deleted and cannot be recovered.</p> <h3>select</h3>
<dl> 
<dt>Arguments: $rs, $where, $attrs</dt> 

</dl>
<p>select takes the name of a resultset from the schema_class, a where hashref and a attrs to pass to -&gt;search. The found data is returned in a array ref where the first row will be the columns list.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
