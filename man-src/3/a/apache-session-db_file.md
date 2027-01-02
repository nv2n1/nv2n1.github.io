---
title: "Apache::Session::DB_File(3)"
name: "apache-session-db_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-db_file/"
description: "Apache::Session::DB_File – An implementation of Apache::Session"
---

<p>Apache::Session::DB_File – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::DB_File;
 tie %hash, 'Apache::Session::DB_File', $id, {
    FileName      =&gt; 'sessions.db',
    LockDirectory =&gt; '/var/lock/sessions',
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the DB_File backing store and the File locking scheme. You must specify the filename of the database file and the directory for locking in arguments to the constructor. See the example, and the documentation for Apache::Session::Store::DB_File and Apache::Session::Lock::File.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::File, Apache::Session::Flex, Apache::Session::MySQL, Apache::Session::Postgres, Apache::Session</p>
