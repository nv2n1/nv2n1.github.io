---
title: "Apache::Session::Store::Postgres(3)"
name: "apache-session-store-postgres"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-postgres/"
description: "Apache::Session::Store::Postgres – Store persistent data in a Postgres database"
---

<p>Apache::Session::Store::Postgres – Store persistent data in a Postgres database</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::Postgres;
 my $store = new Apache::Session::Store::Postgres;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Store::Postgres fulfills the storage interface of Apache::Session. Session data is stored in a Postgres database.</p> <h2>SCHEMA</h2>
<p>To use this module, you will need at least these columns in a table called 'sessions', or another name if you supply the TableName parameter.</p>

<pre> id char(32)     # or however long your session IDs are.
 a_session text  # This has an ~8 KB limit :(
</pre>
<p>To create this schema, you can execute this command using the psql program:</p>

<pre> CREATE TABLE sessions (
    id char(32) not null primary key,
    a_session text
 );
</pre>
<p>If you use some other command, ensure that there is a unique index on the table's id column.</p> <h2>CONFIGURATION</h2>
<p>The module must know what datasource, username, and password to use when connecting to the database. These values can be set using the options hash (see Apache::Session documentation). The options are:</p>
<dl> 
<dt>DataSource</dt> 
 
<dt>UserName</dt> 
 
<dt>Password</dt> 
 
<dt>Handle</dt> 
 
<dt>TableName</dt> 

</dl>
<p>Example:</p>

<pre> tie %hash, 'Apache::Session::Postgres', $id, {
     DataSource =&gt; 'dbi:Pg:dbname=database',
     UserName   =&gt; 'database_user',
     Password   =&gt; 'K00l'
 };
</pre>
<p>Instead, you may pass in an already-opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::Postgres', $id, {
     Handle =&gt; $dbh
 };
</pre> <h2>AUTHOR</h2>
<p>This modules was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;</p>
<p>A fix for the commit policy was contributed by Michael Schout &lt;mschout@gkg.net&gt;</p> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Store::DBI</p>
