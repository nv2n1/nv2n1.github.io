---
title: "CGI::Session::Driver::DBI(3)"
name: "cgi-session-driver-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver-dbi/"
description: "CGI::Session::Driver::DBI – Base class for native DBI-related CGI::Session drivers"
---

<p>CGI::Session::Driver::DBI – Base class for native DBI-related CGI::Session drivers</p> <h2>SYNOPSIS</h2>
<pre><code>    require CGI::Session::Driver::DBI;
    @ISA = qw( CGI::Session::Driver::DBI );</code></pre><h2>DESCRIPTION</h2>
<p>In most cases you can create a new DBI-driven CGI::Session driver by simply creating an empty driver file that inherits from CGI::Session::Driver::DBI. That's exactly what sqlite does. The only reason why this class doesn't suit for a valid driver is its name isn't in lowercase. I'm serious!</p> <h3>NOTES</h3>
<p>CGI::Session::Driver::DBI defines <b>init()</b> method, which makes DBI handle available for drivers in <i>Handle</i> - object attribute regardless of what &quot;\%dsn_args&quot; were used in creating session object. Should your driver require non-standard initialization you have to re-define <b>init()</b> method in your <i>.pm</i> file, but make sure to set 'Handle' - object attribute to database handle (returned by DBI-&gt;connect(...)) if you wish to inherit any of the methods from CGI::Session::Driver::DBI.</p> <h2>STORAGE</h2>
<p>Before you can use any DBI-based session drivers you need to make sure compatible database table is created for CGI::Session to work with. Following command will produce minimal requirements in most SQL databases:</p>

<pre>    CREATE TABLE sessions (
        id CHAR(32) NOT NULL PRIMARY KEY,
        a_session TEXT NOT NULL
    );
</pre>
<p>Your session table can define additional columns, but the above two are required. Name of the session table is expected to be <i>sessions</i> by default. You may use a different name if you wish. To do this you have to pass <i>TableName</i> as part of your &quot; \%dsn_args &quot;:</p>

<pre>    $s = CGI::Session-&gt;new('driver:sqlite', undef, {TableName=&gt;'my_sessions'});
    $s = CGI::Session-&gt;new('driver:mysql', undef,
    {
        TableName=&gt;'my_sessions',
        DataSource=&gt;'dbi:mysql:shopping_cart'.
    });
</pre>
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
</pre> <h2>DRIVER ARGUMENTS</h2>
<p>Following driver arguments are supported:</p>
<dl> 
<dt>DataSource</dt> 
<dd>First argument to be passed to DBI-&gt;<b>connect()</b>. If the driver makes the database connection itself, it will also explicitly disconnect from the database when the driver object is DESTROYed.</dd> 
<dt>User</dt> 
<dd>User privileged to connect to the database defined in &quot;DataSource&quot;.</dd> 
<dt>Password</dt> 
<dd>Password of the <i>User</i> privileged to connect to the database defined in &quot;DataSource&quot;</dd> 
<dt>Handle</dt> 
<dd>An existing DBI database handle object. The handle can be created on demand by providing a code reference as a argument, such as &quot;&lt;sub{DBI-&quot;connect}&gt;&gt;. This way, the database connection is only created if it actually needed. This can be useful when combined with a framework plugin like CGI::Application::Plugin::Session, which creates a CGI::Session object on demand as well. <p>&quot;Handle&quot; will override all the above arguments, if any present.</p> </dd> 
<dt>TableName</dt> 
<dd>Name of the table session data will be stored in.</dd>
</dl> <h2>LICENSING</h2>
<p>For support and licensing information see CGI::Session</p>
