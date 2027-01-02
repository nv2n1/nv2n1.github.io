---
title: "Apache::Session::Lock::Semaphore(3)"
name: "apache-session-lock-semaphore"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-lock-semaphore/"
description: "Apache::Session::Lock::Semaphore – Provides mutual exclusion through semaphores"
---

<p>Apache::Session::Lock::Semaphore – Provides mutual exclusion through semaphores</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Lock::Semaphore;
 my $locker = Apache::Session::Lock::Semaphore-&gt;new;
 die "no semaphores" unless $locker;
 $locker-&gt;acquire_read_lock($ref);
 $locker-&gt;acquire_write_lock($ref);
 $locker-&gt;release_read_lock($ref);
 $locker-&gt;release_write_lock($ref);
 $locker-&gt;release_all_locks($ref);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Lock::semaphore fulfills the locking interface of Apache::Session. Mutual exclusion is achieved through system semaphores and the IPC::Semaphore module.</p> <h2>CONFIGURATION</h2>
<p>The module must know how many semaphores to use, and what semaphore key to use. The number of semaphores has an impact on performance. More semaphores means less lock contention. You should use the maximum number of semaphores that your platform will allow. On stock NetBSD, OpenBSD, and Solaris systems, this is probably 16. On Linux 2.2, this is 32. This module tries to guess the number based on your operating system, but it is safer to configure it yourself.</p>
<p>To set the number of semaphores, you need to pass an argument in the usual Apache::Session style. The name of the argument is NSems, and the value is an integer power of 2. For example:</p>

<pre> tie %s, 'Apache::Session::Blah', $id, {NSems =&gt; 16};
</pre>
<p>You may also need to configure the semaphore key that this package uses. By default, it uses key 31818. You can change this using the argument SemaphoreKey:</p>

<pre> tie %s, 'Apache::Session::Blah', $id, {NSems =&gt; 16, SemaphoreKey =&gt; 42};
</pre> <h2>PROBLEMS</h2>
<p>There are a few problems that people frequently encounter when using this package.</p>
<p>If you get an invalid argument message, that usually means that the system is unhappy with the number of semaphores that you requested. Try decreasing the number of semaphores. The semaphore blocks that this package creates are persistent until the system is rebooted, so if you request 8 semaphores one time and 16 semaphores the next, it won't work. Use the system commands ipcs and ipcrm to inspect and remove unwanted semphore blocks.</p> <h3>Cygwin</h3>
<p>IPC on Cygwin requires running cygserver. Without it, program will exit with &quot;Bad System call&quot; message. It cannot be intercepted with eval.</p>
<p>Read /usr/share/doc/Cygwin/cygserver.README for more information.</p> <h3>Darwin/MacOS X</h3>
<p>Darwin and MacOS X may not have semaphores, see &lt;http://sysnet.ucsd.edu/~bellardo/darwin/sysvsem.html&gt;</p> <h3>*BSD</h3>
<p>Error &quot;No space left on device&quot; means that maximum number of semaphores is reached. See &lt;http://www.postgresql.org/docs/7.3/static/kernel-resources.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
