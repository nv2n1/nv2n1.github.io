---
title: "Apache::Session::Lock::Null(3)"
name: "apache-session-lock-null"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-lock-null/"
description: "Apache::Session::Lock::Null – Does not actually provides mutual exclusion"
---

<p>Apache::Session::Lock::Null – Does not actually provides mutual exclusion</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Lock::Null;
 my $locker = Apache::Session::Lock::Null-&gt;new;
 $locker-&gt;acquire_read_lock($ref);
 $locker-&gt;acquire_write_lock($ref);
 $locker-&gt;release_read_lock($ref);
 $locker-&gt;release_write_lock($ref);
 $locker-&gt;release_all_locks($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Lock::Null fulfills the locking interface of Apache::Session, without actually doing any work. This is the module to use if you want maximum performance and don't actually need locking.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
