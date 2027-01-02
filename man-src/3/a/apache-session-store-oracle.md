---
title: "Apache::Session::Store::Oracle(3)"
name: "apache-session-store-oracle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-oracle/"
description: "Apache::Session::Store::Oracle – Store persistent data in a Oracle database"
---

<p>Apache::Session::Store::Oracle – Store persistent data in a Oracle database</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::Oracle;
 my $store = new Apache::Session::Store::Oracle;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Store::Oracle fulfills the storage interface of Apache::Session. Session data is stored in a Oracle database.</p> <h2>SCHEMA</h2>
<p>To use this module, you will need at least these columns in a table called 'sessions':</p>

<pre> id varchar2(32)     # or however long your session IDs are.
 a_session long
</pre>
<p>To create this schema, you can execute this command using the sqlplus program:</p>

<pre> CREATE TABLE sessions (
    id varchar2(32) not null primary key,
    a_session long
 );
</pre>
<p>If you use some other command, ensure that there is a unique index on the table's id column.</p> <h2>CONFIGURATION</h2>
<p>The module must know what datasource, username, and password to use when connecting to the database. These values can be set using the options hash (see Apache::Session documentation). The options are DataSource, UserName, and Password.</p>
<p>Example:</p>

<pre> tie %hash, 'Apache::Session::Oracle', $id, {
     DataSource =&gt; 'dbi:Oracle:database',
     UserName   =&gt; 'database_user',
     Password   =&gt; 'K00l'
 };
</pre>
<p>Instead, you may pass in an already-opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::Oracle', $id, {
     Handle =&gt; $dbh
 };
</pre>
<p>The last option is LongReadLen, which specifies the maximum size of the session object. If not supplied, the default maximum size is 8 KB.</p> <h2>AUTHOR</h2>
<p>This modules was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;</p>
<p>A fix for the commit policy was contributed by Michael Schout &lt;mschout@gkg.net&gt;</p> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Store::DBI</p>
