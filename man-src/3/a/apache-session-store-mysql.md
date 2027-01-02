---
title: "Apache::Session::Store::MySQL(3)"
name: "apache-session-store-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-mysql/"
description: "Apache::Session::Store::MySQL – Store persistent data in a MySQL database"
---

<p>Apache::Session::Store::MySQL – Store persistent data in a MySQL database</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::MySQL;
 my $store = new Apache::Session::Store::MySQL;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Store::MySQL fulfills the storage interface of Apache::Session. Session data is stored in a MySQL database.</p> <h2>SCHEMA</h2>
<p>To use this module, you will need at least these columns in a table called 'sessions', or another table name if you provide the TableName argument:</p>

<pre> id char(32)     # or however long your session IDs are.
 a_session blob  # or varbinary if you plan to use a big session (&gt;64k after serialization)
</pre>
<p>To create this schema, you can execute this command using the mysql program:</p>

<pre> CREATE TABLE sessions (
    id char(32) not null primary key,
    a_session blob
 );
</pre>
<p>If you use some other command, ensure that there is a unique index on the table's id column.</p> <h2>CONFIGURATION</h2>
<p>The module must know what datasource, username, and password to use when connecting to the database. These values can be set using the options hash (see Apache::Session documentation). The options are:</p>
<dl> 
<dt>DataSource</dt> 
 
<dt>UserName</dt> 
 
<dt>Password</dt> 
 
<dt>TableName</dt> 
 
<dt>Handle</dt> 

</dl>
<p>Example:</p>

<pre> tie %hash, 'Apache::Session::MySQL', $id, {
     DataSource =&gt; 'dbi:mysql:database',
     UserName   =&gt; 'database_user',
     Password   =&gt; 'K00l',
     TableName  =&gt; 'sessions'
 };
</pre>
<p>Instead, you may pass in an already-opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::MySQL', $id, {
     Handle =&gt; $dbh
 };
</pre> <h2>AUTHOR</h2>
<p>This modules was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
