---
title: "Apache::Session::Store::Informix(3)"
name: "apache-session-store-informix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-informix/"
description: "Apache::Session::Store::Informix – Store persistent data in a Informix database"
---

<p>Apache::Session::Store::Informix – Store persistent data in a Informix database</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::Informix;
 my $store = new Apache::Session::Store::Informix;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Store::Informix fulfills the storage interface of Apache::Session. Session data is stored in a Informix database.</p> <h2>SCHEMA</h2>
<p>To use this module, you will need at least these columns in a table called 'sessions':</p>

<pre> id char(32)     # or however long your session IDs are.
 a_session lvarchar
</pre>
<p>To create this schema, you can execute this command using the sqlplus program:</p>

<pre> CREATE TABLE sessions (
    id char(32) not null primary key,
    a_session lvarchar
 );
</pre>
<p>If you use some other command, ensure that there is a unique index on the table's id column.</p> <h2>CONFIGURATION</h2>
<p>The module must know what datasource, username, and password to use when connecting to the database. These values can be set using the options hash (see Apache::Session documentation). The options are DataSource, UserName, and Password.</p>
<p>Example:</p>

<pre> tie %hash, 'Apache::Session::Informix', $id, {
     DataSource =&gt; 'dbi:Informix:database',
     UserName   =&gt; 'database_user',
     Password   =&gt; 'K00l'
 };
</pre>
<p>Instead, you may pass in an already-opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::Informix', $id, {
     Handle =&gt; $dbh
 };
</pre>
<p>The last option is LongReadLen, which specifies the maximum size of the session object. If not supplied, the default maximum size is 8 KB.</p> <h2>AUTHOR</h2>
<p>This module was written by Mike Langen &lt;mike.langen@tamedia.ch&gt;, based on the original for Oracle.</p> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Store::DBI</p>
