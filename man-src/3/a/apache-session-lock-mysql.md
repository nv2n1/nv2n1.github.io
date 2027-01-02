---
title: "Apache::Session::Lock::MySQL(3)"
name: "apache-session-lock-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-lock-mysql/"
description: "Apache::Session::Lock::MySQL – Provides mutual exclusion using MySQL"
---

<p>Apache::Session::Lock::MySQL – Provides mutual exclusion using MySQL</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Lock::MySQL;
 my $locker = Apache::Session::Lock::MySQL-&gt;new();
 $locker-&gt;acquire_read_lock($ref);
 $locker-&gt;acquire_write_lock($ref);
 $locker-&gt;release_read_lock($ref);
 $locker-&gt;release_write_lock($ref);
 $locker-&gt;release_all_locks($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Lock::MySQL fulfills the locking interface of Apache::Session. Mutual exclusion is achieved through the use of MySQL's GET_LOCK and RELEASE_LOCK functions. MySQL does not support the notion of read and write locks, so this module only supports exclusive locks. When you request a shared read lock, it is instead promoted to an exclusive write lock.</p> <h2>CONFIGURATION</h2>
<p>The module must know how to connect to your MySQL database to acquire locks. You must provide a datasource name, a user name, and a password. These options are passed in the usual Apache::Session style, and are very similar to the options for Apache::Session::Store::MySQL. Example:</p>

<pre> tie %hash, 'Apache::Session::MySQL', $id, {
     LockDataSource =&gt; 'dbi:mysql:database',
     LockUserName   =&gt; 'database_user',
     LockPassword   =&gt; 'K00l'
 };
</pre>
<p>Instead, you may pass in an already opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::MySQL', $id, {
     LockHandle =&gt; $dbh
 };
</pre> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
