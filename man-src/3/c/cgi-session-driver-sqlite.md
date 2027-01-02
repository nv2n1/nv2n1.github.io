---
title: "CGI::Session::Driver::sqlite(3)"
name: "cgi-session-driver-sqlite"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver-sqlite/"
description: "CGI::Session::Driver::sqlite – CGI::Session driver for SQLite"
---

<p>CGI::Session::Driver::sqlite – CGI::Session driver for SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>    $s = CGI::Session-&gt;new("driver:sqlite", $sid, {DataSource=&gt;'/my/folder/sessions.sqlt'});
    $s = CGI::Session-&gt;new("driver:sqlite", $sid, {Handle=&gt;$dbh});</code></pre><p>or</p><pre><code>    $s = CGI::Session-&gt;new('driver:sqlite', undef,
    {
        TableName=&gt;'session',
        IdColName=&gt;'my_id',
        DataColName=&gt;'my_data',
        Handle=&gt;$dbh,
    });</code></pre><h2>DESCRIPTION</h2>
<p><b>sqlite</b> driver stores session data in SQLite files using DBD::SQLite DBI driver. More details see CGI::Session::Driver::DBI, its parent class.</p> <h2>DRIVER ARGUMENTS</h2>
<p>Supported driver arguments are <i>DataSource</i> and <i>Handle</i>. <b>At most</b> only one of these arguments can be set while creating session object.</p>
<p><i>DataSource</i> should be in the form of &quot;dbi:SQLite:dbname=/path/to/db.sqlt&quot;. If &quot;dbi:SQLite:&quot; is missing it will be prepended for you. If <i>Handle</i> is present it should be database handle ($dbh) returned by <b>DBI::connect()</b>.</p>
<p>As of version 1.7 of this driver, the third argument is <b>NOT</b> optional. Using a default database in the temporary directory is a security risk since anyone on the machine can create and/or read your session data. If you understand these risks and still want the old behavior, you can set the &quot;DataSource&quot; option to <i>'/tmp/sessions.sqlt'</i>.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None known.</p> <h2>LICENSING</h2>
<p>For support and licensing see CGI::Session</p>
