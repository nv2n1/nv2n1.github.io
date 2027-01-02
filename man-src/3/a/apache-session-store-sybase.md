---
title: "Apache::Session::Store::Sybase(3)"
name: "apache-session-store-sybase"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-sybase/"
description: "Apache::Session::Store::Sybase – Store persistent data in a Sybase database"
---

<p>Apache::Session::Store::Sybase – Store persistent data in a Sybase database</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::Sybase;
 my $store = new Apache::Session::Store::MySQL;
 $store-&gt;insert( $ref );
 $store-&gt;update( $ref );
 $store-&gt;materialize( $ref );
 $store-&gt;remove( $ref );</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Store::Sybase fulfills the storage interface of Apache::Session. Session data is stored in a Sybase database.</p> <h2>SCHEMA</h2>
<p>To use this module, you will need at least these columns in a table called 'sessions':</p>

<pre> id        CHAR(32)     # or however long your session IDs are.
 a_session IMAGE
</pre>
<p>To create this schema, you can execute this command using the isql or sqsh programs:</p>

<pre> CREATE TABLE sessions (
    id         CHAR(32) not null primary key,
    a_session  TEXT
 )
 go
</pre>
<p>If you use some other command, ensure that there is a unique index on the id column of the table</p> <h2>CONFIGURATION</h2>
<p>The module must know what datasource, username, and password to use when connecting to the database. These values can be set using the options hash (see Apache::Session documentation). The options are:</p>
<dl> 
<dt>DataSource</dt> 
 
<dt>UserName</dt> 
 
<dt>Password</dt> 

</dl>
<p>Example:</p>

<pre> tie %hash, 'Apache::Session::Sybase', $id, {
     DataSource =&gt; 'dbi:Sybase:database=db;server=server',
     UserName   =&gt; 'database_user',
     Password   =&gt; 'K00l',
     Commit     =&gt; 1,
 };
</pre>
<p>Instead, you may pass in an already-opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::Sybase', $id, {
     Handle =&gt; $dbh
 };
</pre>
<p>Additional arguments you can pass to the backing store are:</p>
<dl> 
<dt>Commit - whether we should commit any changes; if you pass in an already-open database handle that has AutoCommit set to a true value, you do not need to set this. If you let Apache::Session::Store::Sybase create your database, handle, you must set this to a true value, otherwise, your changes will not be saved</dt> 
 
<dt>textsize - the value we should pass to the 'set textsize ' command that sets the max size of the IMAGE field. Default is 32K (at least in Sybase ASE 11.9.2).</dt> 

</dl> <h2>AUTHOR</h2>
<p>This module was based on Apache::Session::Store::Oracle which was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;; it was modified by Chris Winters &lt;chris@cwinters.com&gt; to work with Apache::Session 1.5+ with changes from earlier version of Apache::Session::DBI::Sybase from Mark Landry &lt;mdlandry@lincoln.midcoast.com&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
