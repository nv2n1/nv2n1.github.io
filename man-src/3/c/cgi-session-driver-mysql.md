---
title: "CGI::Session::Driver::mysql(3)"
name: "cgi-session-driver-mysql"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver-mysql/"
description: "CGI::Session::Driver::mysql – CGI::Session driver for MySQL database"
---

<p>CGI::Session::Driver::mysql – CGI::Session driver for MySQL database</p> <h2>SYNOPSIS</h2>
<pre><code>    $s = CGI::Session-&gt;new( 'driver:mysql', $sid);
    $s = CGI::Session-&gt;new( 'driver:mysql', $sid, { DataSource  =&gt; 'dbi:mysql:test',
                                                   User        =&gt; 'sherzodr',
                                                   Password    =&gt; 'hello' });
    $s = CGI::Session-&gt;new( 'driver:mysql', $sid, { Handle =&gt; $dbh } );</code></pre><h2>DESCRIPTION</h2>
<p><b>mysql</b> stores session records in a MySQL table. For details see CGI::Session::Driver::DBI, its parent class.</p>
<p>It's especially important for the MySQL driver that the session ID column be defined as a primary key, or at least &quot;unique&quot;, like this:</p>

<pre> CREATE TABLE sessions (
     id CHAR(32) NOT NULL PRIMARY KEY,
     a_session TEXT NOT NULL
  );
</pre>
<p>To use different column names, change the 'create table' statement, and then simply do this:</p>

<pre>    $s = CGI::Session-&gt;new('driver:mysql', undef,
    {
        TableName=&gt;'session',
        IdColName=&gt;'my_id',
        DataColName=&gt;'my_data',
        DataSource=&gt;'dbi:mysql:project',
    });
</pre>
<p>or</p>

<pre>    $s = CGI::Session-&gt;new('driver:mysql', undef,
    {
        TableName=&gt;'session',
        IdColName=&gt;'my_id',
        DataColName=&gt;'my_data',
        Handle=&gt;$dbh,
    });
</pre> <h3>DRIVER ARGUMENTS</h3>
<p><b>mysql</b> driver supports all the arguments documented in CGI::Session::Driver::DBI. In addition, <i>DataSource</i> argument can optionally leave leading &quot;dbi:mysql:&quot; string out:</p>

<pre>    $s = CGI::Session-&gt;new( 'driver:mysql', $sid, {DataSource=&gt;'shopping_cart'});
    # is the same as:
    $s = CGI::Session-&gt;new( 'driver:mysql', $sid, {DataSource=&gt;'dbi:mysql:shopping_cart'});
</pre> <h3>BACKWARDS COMPATIBILITY</h3>
<p>As of V 4.30, the global variable $CGI::Session::MySQL::TABLE_NAME cannot be used to set the session table's name.</p>
<p>This is due to changes in CGI::Session::Driver's <b>new()</b> method, which now allows the table's name to be changed (as well as allowing both the 'id' column name and the 'a_session' column name to be changed).</p>
<p>See the documentation for CGI::Session::Driver::DBI for details.</p>
<p>In particular, the new syntax for new() applies to all database drivers, whereas the old - and bad - global variable method only applied to MySQL.</p>
<p>Alternately, call $session -&gt; table_name('new_name') just after creating the session object if you wish to change the session table's name.</p> <h2>LICENSING</h2>
<p>For support and licensing see CGI::Session.</p>
