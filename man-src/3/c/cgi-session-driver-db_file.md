---
title: "CGI::Session::Driver::db_file(3)"
name: "cgi-session-driver-db_file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-driver-db_file/"
description: "CGI::Session::Driver::db_file – CGI::Session driver for BerkeleyDB using DB_File"
---

<p>CGI::Session::Driver::db_file – CGI::Session driver for BerkeleyDB using DB_File</p> <h2>SYNOPSIS</h2>
<pre><code>    $s = CGI::Session-&gt;new("driver:db_file", $sid);
    $s = CGI::Session-&gt;new("driver:db_file", $sid, {FileName=&gt;'/tmp/cgisessions.db'});</code></pre><h2>DESCRIPTION</h2>
<p><b>db_file</b> stores session data in BerkelyDB file using DB_File - Perl module. All sessions will be stored in a single file, specified in <i>FileName</i> driver argument as in the above example. If <i>FileName</i> isn't given, defaults to <i>/tmp/cgisess.db</i>, or its equivalent on a non-UNIX system.</p>
<p>If the directory hierarchy leading to the file does not exist, will be created for you.</p>
<p>This module takes a <b>UMask</b> option which will be used if DB_File has to create the database file for you. By default the umask is 0660.</p> <h2>LICENSING</h2>
<p>For support and licensing information see CGI::Session</p>
