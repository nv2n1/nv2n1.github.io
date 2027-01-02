---
title: "dbicadmin(1)"
name: "dbicadmin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbicadmin/"
description: "dbicadmin – utility for administrating DBIx::Class schemata"
---

<p>dbicadmin – utility for administrating DBIx::Class schemata</p> <h2>SYNOPSIS</h2>
<p>dbicadmin: [-I] [long options...]</p><pre><code>  deploy a schema to a database
  dbicadmin --schema=MyApp::Schema \
    --connect='["dbi:SQLite:my.db", "", ""]' \
    --deploy
  update an existing record
  dbicadmin --schema=MyApp::Schema --class=Employee \
    --connect='["dbi:SQLite:my.db", "", ""]' \
    --op=update --set='{ "name": "New_Employee" }'</code></pre><h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>--create</b></dt> 
<dd>Create version diffs needs preversion</dd> 
<dt><b>--upgrade</b></dt> 
<dd>Upgrade the database to the current schema</dd> 
<dt><b>--install</b></dt> 
<dd>Install the schema version tables to an existing database</dd> 
<dt><b>--deploy</b></dt> 
<dd>Deploy the schema to the database</dd> 
<dt><b>--select</b></dt> 
<dd>Select data from the schema</dd> 
<dt><b>--insert</b></dt> 
<dd>Insert data into the schema</dd> 
<dt><b>--update</b></dt> 
<dd>Update data in the schema</dd> 
<dt><b>--delete</b></dt> 
<dd>Delete data from the schema</dd> 
<dt><b>--op</b></dt> 
<dd>compatibility option all of the above can be supplied as --op=&lt;action&gt;</dd> 
<dt><b>--help</b></dt> 
<dd>display this help</dd>
</dl> <h3>Arguments</h3>
<dl> 
<dt><b>--config-file</b> or <b>--config</b></dt> 
<dd>Supply the config file for parsing by Config::Any</dd> 
<dt><b>--connect-info</b></dt> 
<dd>Supply the connect info as trailing options e.g. --connect-info dsn=&lt;dsn&gt; user=&lt;user&gt; password=&lt;pass&gt;</dd> 
<dt><b>--connect</b></dt> 
<dd>Supply the connect info as a JSON-encoded structure, e.g. an --connect=[&quot;dsn&quot;,&quot;user&quot;,&quot;pass&quot;]</dd> 
<dt><b>--schema-class</b></dt> 
<dd>The class of the schema to load</dd> 
<dt><b>--config-stanza</b></dt> 
<dd>Where in the config to find the connection_info, supply in form MyApp::Model::DB</dd> 
<dt><b>--resultset</b> or <b>--resultset-class</b> or <b>--class</b></dt> 
<dd>The resultset to operate on for data manipulation</dd> 
<dt><b>--sql-dir</b></dt> 
<dd>The directory where sql diffs will be created</dd> 
<dt><b>--sql-type</b></dt> 
<dd>The RDBMs flavour you wish to use</dd> 
<dt><b>--version</b></dt> 
<dd>Supply a version install</dd> 
<dt><b>--preversion</b></dt> 
<dd>The previous version to diff against</dd> 
<dt><b>--set</b></dt> 
<dd>JSON data used to perform data operations</dd> 
<dt><b>--attrs</b></dt> 
<dd>JSON string to be used for the second argument for search</dd> 
<dt><b>--where</b></dt> 
<dd>JSON string to be used for the where clause of search</dd> 
<dt><b>--force</b></dt> 
<dd>Be forceful with some operations</dd> 
<dt><b>--trace</b></dt> 
<dd>Turn on DBIx::Class trace output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Be less verbose</dd> 
<dt><b>-I</b></dt> 
<dd>Same as perl's -I, prepended to current @INC</dd>
</dl> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself</p>
