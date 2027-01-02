---
title: "CGI::Session::Driver::postgresql(3)"
name: "cgi-session-driver-postgresql"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver-postgresql/"
description: "CGI::Session::Driver::postgresql – PostgreSQL driver for CGI::Session"
---

<p>CGI::Session::Driver::postgresql – PostgreSQL driver for CGI::Session</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Session;
    $session = CGI::Session-&gt;new("driver:PostgreSQL", undef, {Handle=&gt;$dbh});</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Session::PostgreSQL is a CGI::Session driver to store session data in a PostgreSQL table.</p> <h2>STORAGE</h2>
<p>Before you can use any DBI-based session drivers you need to make sure compatible database table is created for CGI::Session to work with. Following command will produce minimal requirements in most SQL databases:</p>

<pre>    CREATE TABLE sessions (
        id CHAR(32) NOT NULL PRIMARY KEY,
        a_session BYTEA NOT NULL
    );
</pre>
<p>and within your code use:</p>

<pre>    use CGI::Session;
    $session = CGI::Session-&gt;new(&quot;driver:PostgreSQL&quot;, undef, {Handle=&gt;$dbh, ColumnType=&gt;&quot;binary&quot;});
</pre>
<p>Please note the <i>ColumnType</i> argument. PostgreSQL's text type has problems when trying to hold a null character. (Known as &quot;\0&quot; in Perl, not to be confused with SQL <i>NULL</i>). If you know there is no chance of ever having a null character in the serialized data, you can leave off the <i>ColumnType</i> attribute. Using a <i>BYTEA</i> column type and &quot;ColumnType =&gt; 'binary'&quot; is recommended when using Storable as the serializer or if there's any possibility that a null value will appear in any of the serialized data.</p>
<p>To use different column names, change the 'create table' statement, and then simply do this:</p>

<pre>    $s = CGI::Session-&gt;new('driver:pg', undef,
    {
        TableName=&gt;'session',
        IdColName=&gt;'my_id',
        DataColName=&gt;'my_data',
        DataSource=&gt;'dbi:pg:dbname=project',
    });
</pre>
<p>or</p>

<pre>    $s = CGI::Session-&gt;new('driver:pg', undef,
    {
        TableName=&gt;'session',
        IdColName=&gt;'my_id',
        DataColName=&gt;'my_data',
        Handle=&gt;$dbh,
    });
</pre>
<p>For more details see CGI::Session::Driver::DBI, parent class.</p>
<p>Also see sqlite driver, which exercises different method for dealing with binary data.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Cosimo Streppone. All rights reserved. This library is free software and can be modified and distributed under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Cosimo Streppone &lt;cosimo@cpan.org&gt;, heavily based on the CGI::Session::MySQL driver by Sherzod Ruzmetov, original author of CGI::Session.</p>
<p>Matt LeBlanc contributed significant updates for the 4.0 release.</p> <h2>LICENSING</h2>
<p>For additional support and licensing see CGI::Session</p>
