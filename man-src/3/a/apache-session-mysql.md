---
title: "Apache::Session::MySQL(3)"
name: "apache-session-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-mysql/"
description: "Apache::Session::MySQL – An implementation of Apache::Session"
---

<p>Apache::Session::MySQL – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::MySQL;
 #if you want Apache::Session to open new DB handles:
 tie %hash, 'Apache::Session::MySQL', $id, {
    DataSource =&gt; 'dbi:mysql:sessions',
    UserName   =&gt; $db_user,
    Password   =&gt; $db_pass,
    LockDataSource =&gt; 'dbi:mysql:sessions',
    LockUserName   =&gt; $db_user,
    LockPassword   =&gt; $db_pass
 };
 #or, if your handles are already opened:
 tie %hash, 'Apache::Session::MySQL', $id, {
    Handle     =&gt; $dbh,
    LockHandle =&gt; $dbh
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses the MySQL backing store and the MySQL locking scheme. See the example, and the documentation for Apache::Session::Store::MySQL and Apache::Session::Lock::MySQL for more details.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::File, Apache::Session::Flex, Apache::Session::DB_File, Apache::Session::Postgres, Apache::Session</p>
