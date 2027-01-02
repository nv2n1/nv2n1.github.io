---
title: "Apache::Session::Lock::Sybase(3)"
name: "apache-session-lock-sybase"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-lock-sybase/"
description: "Apache::Session::Lock::Sybase – Provides mutual exclusion using Sybase"
---

<p>Apache::Session::Lock::Sybase – Provides mutual exclusion using Sybase</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Lock::Sybase;
 my $locker = Apache::Session::Lock::Sybase-&gt;new;
 $locker-&gt;acquire_read_lock($ref);
 $locker-&gt;acquire_write_lock($ref);
 $locker-&gt;release_read_lock($ref);
 $locker-&gt;release_write_lock($ref);
 $locker-&gt;release_all_locks($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Lock::Sybase fulfills the locking interface of Apache::Session. Mutual exclusion is achieved through the use of Sybase's sp_getapplock and sp_releaseapplock functions. Sybase does not support the notion of read and write locks, so this module only supports exclusive locks. When you request a shared read lock, it is instead promoted to an exclusive write lock.</p> <h2>CONFIGURATION</h2>
<p>The module must know how to connect to your MySQL database to acquire locks. You must provide a datasource name, a user name, and a password. These options are passed in the usual Apache::Session style, and are very similar to the options for Apache::Session::Store::Sybase. Example:</p>

<pre> tie %hash, 'Apache::Session::Sybase', $id, {
     LockDataSource =&gt; 'dbi:sybase:database',
     LockUserName   =&gt; 'database_user',
     LockPassword   =&gt; 'K00l'
 };
</pre>
<p>Instead, you may pass in an already opened DBI handle to your database.</p>

<pre> tie %hash, 'Apache::Session::Sybase', $id, {
     LockHandle =&gt; $dbh
 };
</pre> <h2>AUTHOR</h2>
<p>This module was written by Oliver Maul &lt;oli@42.nu&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
