---
title: "KiokuDB::Backend::DBI(3)"
name: "kiokudb-backend-dbi"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-dbi/"
description: "KiokuDB::Backend::DBI – DBI backend for KiokuDB"
---

<p>KiokuDB::Backend::DBI – DBI backend for KiokuDB</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dir = KiokuDB-&gt;connect(
        "dbi:mysql:foo",
        user     =&gt; "blah",
        password =&gt; "moo',
        columns  =&gt; [
            # specify extra columns for the 'entries' table
            # in the same format you pass to DBIC's add_columns
            name =&gt; {
                data_type =&gt; "varchar",
                is_nullable =&gt; 1, # probably important
            },
        ],
    );
    $dir-&gt;search({ name =&gt; "foo" }); # SQL::Abstract</code></pre><h2>DESCRIPTION</h2>
<p>This backend for KiokuDB leverages existing DBI accessible databases.</p>
<p>The schema is based on two tables, &quot;entries&quot; and &quot;gin_index&quot; (the latter is only used if a Search::GIN extractor is specified).</p>
<p>The &quot;entries&quot; table has two main columns, &quot;id&quot; and &quot;data&quot; (currently in JSPON format, in the future the format will be pluggable), and additional user specified columns.</p>
<p>The user specified columns are extracted from inserted objects using a callback (or just copied for simple scalars), allowing SQL where clauses to be used for searching.</p> <h2>COLUMN EXTRACTIONS</h2>
<p>The columns are specified using a DBIx::Class::ResultSource instance.</p>
<p>One additional column info parameter is used, &quot;extract&quot;, which is called as a method on the inserted object with the column name as the only argument. The return value from this callback will be used to populate the column.</p>
<p>If the column extractor is omitted then the column will contain a copy of the entry data key by the same name, if it is a plain scalar. Otherwise the column will be &quot;NULL&quot;.</p>
<p>These columns are only used for lookup purposes, only &quot;data&quot; is consulted when loading entries.</p> <h2>DBIC INTEGRATION</h2>
<p>This backend is layered on top of DBIx::Class::Storage::DBI and reused DBIx::Class::Schema for DDL.</p>
<p>Because of this objects from a DBIx::Class::Schema can refer to objects in the KiokuDB entries table, and vice versa.</p>
<p>For more details see DBIx::Class::Schema::KiokuDB.</p> <h2>SUPPORTED DATABASES</h2>
<p>This driver has been tested with MySQL 5 (4.1 should be the minimal supported version), SQLite 3, and PostgreSQL 8.3.</p>
<p>The SQL code is reasonably portable and should work with most databases. Binary column support is required when using the Storable serializer.</p> <h3>Transactions</h3>
<p>For reasons of performance and ease of use database vendors ship with read committed transaction isolation by default.</p>
<p>This means that read locks are <b>not</b> acquired when data is fetched from the database, allowing it to be updated by another writer. If the current transaction then updates the value it will be silently overwritten.</p>
<p>IMHO this is a much bigger problem when the data is unstructured. This is because data is loaded and fetched in potentially smaller chunks, increasing the risk of phantom reads.</p>
<p>Unfortunately enabling truly isolated transaction semantics means that &quot;txn_commit&quot; may fail due to a lock contention, forcing you to repeat your transaction. Arguably this is more correct &quot;read comitted&quot;, which can lead to race conditions.</p>
<p>Enabling repeatable read or serializable transaction isolation prevents transactions from interfering with eachother, by ensuring all data reads are performed with a shared lock.</p>
<p>For more information on isolation see &lt;http://en.wikipedia.org/wiki/Isolation_(computer_science)&gt;</p>
<p><i>SQLite</i></p>
<p>SQLite provides serializable isolation by default.</p>
<p>&lt;http://www.sqlite.org/pragma.html#pragma_read_uncommitted&gt;</p>
<p><i>MySQL</i></p>
<p>MySQL provides read committed isolation by default.</p>
<p>Serializable level isolation can be enabled by by default by changing the &quot;transaction-isolation&quot; global variable,</p>
<p>&lt;http://dev.mysql.com/doc/refman/5.1/en/set-transaction.html#isolevel_serializable&gt;</p>
<p><i>PostgreSQL</i></p>
<p>PostgreSQL provides read committed isolation by default.</p>
<p>Repeatable read or serializable isolation can be enabled by setting the default transaction isolation level, or using the &quot;SET TRANSACTION&quot; SQL statement.</p>
<p>&lt;http://www.postgresql.org/docs/8.3/interactive/transaction-iso.html&gt;, &lt;http://www.postgresql.org/docs/8.3/interactive/runtime-config-client.html#GUC-DEFAULT-TRANSACTION-ISOLATION&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>schema</dt> 
<dd>Created automatically. <p>This is DBIx::Class::Schema object that is used for schema deployment, connectivity and transaction handling.</p> </dd> 
<dt>connect_info</dt> 
<dd>An array reference whose contents are passed to &quot;connect&quot; in DBIx::Class::Schema. <p>If omitted will be created from the attrs &quot;dsn&quot;, &quot;user&quot;, &quot;password&quot; and &quot;dbi_attrs&quot;.</p> </dd> 
<dt>dsn</dt> 
 
<dt>user</dt> 
 
<dt>password</dt> 
 
<dt>dbi_attrs</dt> 
<dd>Convenience attrs for connecting using &quot;connect&quot; in KiokuDB. <p>User in &quot;connect_info&quot;'s builder.</p> </dd> 
<dt>columns</dt> 
<dd>Additional columns, see &quot;COLUMN EXTRACTIONS&quot;.</dd> 
<dt>serializer</dt> 
<dd>KiokuDB::Serializer. Coerces from a string, too:  <pre>    KiokuDB-&gt;connect(&quot;dbi:...&quot;, serializer =&gt; &quot;storable&quot;);
    </pre> <p>Defaults to KiokuDB::Serializer::JSON.</p> </dd> 
<dt>create</dt> 
<dd>If true the existence of the tables will be checked for and the DB will be deployed if not. <p>Defaults to false.</p> </dd> 
<dt>extract</dt> 
<dd>An optional Search::GIN::Extract used to create the &quot;gin_index&quot; entries. <p>Usually Search::GIN::Extract::Callback.</p> </dd> 
<dt>schema_hook</dt> 
<dd>A hook that is called on the backend object as a method with the schema as the argument just before connecting. <p>If you need to modify the schema in some way (adding indexes or constraints) this is where it should be done.</p> </dd> 
<dt>for_update</dt> 
<dd>If true (the defaults), will cause all select statement to be issued with a &quot;FOR UPDATE&quot; modifier on MySQL, Postgres and Oracle. <p>This is highly reccomended because these database provide low isolation guarantees as configured out the box, and highly interlinked graph databases are much more susceptible to corruption because of lack of transcational isolation than normalized relational databases.</p> </dd> 
<dt>sqlite_sync_mode</dt> 
<dd>If this attribute is set and the underlying database is SQLite, then &quot;PRAGMA syncrhonous=...&quot; will be issued with this value. <p>Can be &quot;OFF&quot;, &quot;NORMAL&quot; or &quot;FULL&quot; (SQLite's default), or 0, 1, or 2.</p> <p>See &lt;http://www.sqlite.org/pragma.html#pragma_synchronous&gt;.</p> </dd> 
<dt>mysql_strict</dt> 
<dd>If true (the default), sets MySQL's strict mode. <p>This is <b>HIGHLY</b> reccomended, or you may enjoy some of MySQL's more interesting features, like automatic data loss when the columns are too narrow.</p> <p>See &lt;http://dev.mysql.com/doc/refman/5.0/en/server-sql-mode.html&gt; and DBIx::Class::Storage::DBI::mysql for more details.</p> </dd> 
<dt>on_connect_call</dt> 
<dd>See DBIx::Class::Storage::DBI. <p>This attribute is constructed based on the values of &quot;mysql_version&quot; and &quot;sqlite_sync_mode&quot;, but may be overridden if you need more control.</p> </dd> 
<dt>dbic_attrs</dt> 
<dd>See DBIx::Class::Storage::DBI. <p>Defaults to</p>  <pre>    { on_connect_call =&gt; $self-&gt;on_connect_call }
    </pre> </dd> 
<dt>batch_size</dt> 
<dd>SQL that deals with entries run in batches of the amount provided in &quot;batch_size&quot;. If it is not provided, the statements will run in a single batch. <p>This solves the issue with SQLite where lists can only handle 999 elements at a time. &quot;batch_size&quot; will be set to 999 by default if the driver in use is SQLite.</p> </dd>
</dl> <h2>METHODS</h2>
<p>See KiokuDB::Backend and the various roles for more info.</p>
<dl> 
<dt>deploy</dt> 
<dd>Calls &quot;deploy&quot; in DBIx::Class::Schema. <p>Deployment to MySQL requires that you specify something like:</p>  <pre>    $dir-&gt;backend-&gt;deploy({ producer_args =&gt; { mysql_version =&gt; 4 } });
    </pre> <p>because MySQL versions before 4 did not have support for boolean types, and the schema emitted by SQL::Translator will not work with the queries used.</p> </dd> 
<dt>drop_tables</dt> 
<dd>Drops the &quot;entries&quot; and &quot;gin_index&quot; tables.</dd>
</dl> <h2>TROUBLESHOOTING</h2> <h3>I get &quot;unexpected end of string while parsing JSON string&quot;</h3>
<p>You are problably using MySQL, which comes with a helpful data compression feature: when your serialized objects are larger than the maximum size of a &quot;BLOB&quot; column MySQL will simply shorten it for you.</p>
<p>Why &quot;BLOB&quot; defaults to 64k, and how on earth someone would consider silent data truncation a sane default I could never fathom, but nevertheless MySQL does allow you to disable this by setting the &quot;strict&quot; SQL mode in the configuration.</p>
<p>To resolve the actual problem (though this obviously won't repair your lost data), alter the entries table so that the &quot;data&quot; column uses the nonstandard &quot;LONGBLOB&quot; datatype.</p> <h2>VERSION CONTROL</h2>
<p>KiokuDB-Backend-DBI is maintained using Git. Information about the repository is available on &lt;http://www.iinteractive.com/kiokudb/&gt;</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
