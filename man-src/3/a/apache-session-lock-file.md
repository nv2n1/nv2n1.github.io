---
title: "Apache::Session::Lock::File(3)"
name: "apache-session-lock-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-lock-file/"
description: "Apache::Session::Lock::File – Provides mutual exclusion using flock"
---

<p>Apache::Session::Lock::File – Provides mutual exclusion using flock</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Lock::File;
 my $locker = Apache::Session::Lock::File-&gt;new;
 $locker-&gt;acquire_read_lock($ref);
 $locker-&gt;acquire_write_lock($ref);
 $locker-&gt;release_read_lock($ref);
 $locker-&gt;release_write_lock($ref);
 $locker-&gt;release_all_locks($ref);
 $locker-&gt;clean($dir, $age);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Lock::File fulfills the locking interface of Apache::Session. Mutual exclusion is achieved through the use of temporary files and the &quot;flock&quot; function.</p> <h2>CONFIGURATION</h2>
<p>The module must know where to create its temporary files. You must pass an argument in the usual Apache::Session style. The name of the argument is LockDirectory and its value is the path where you want the lockfiles created. Example:</p>

<pre> tie %s, 'Apache::Session::Blah', $id, {LockDirectory =&gt; '/var/lock/sessions'}
</pre>
<p>If you do not supply this argument, temporary files will be created in /tmp.</p> <h2>NOTES</h2> <h3>clean</h3>
<p>This module does not unlink temporary files, because it interferes with proper locking. This can cause problems on certain systems (Linux) whose file systems (ext2) do not perform well with lots of files in one directory. To prevent this you should use a script to clean out old files from your lock directory. The meaning of old is left as a policy decision for the implementor, but a method is provided for implementing that policy. You can use the &quot;clean&quot; method of this module to remove files unmodified in the last $age seconds. Example:</p>

<pre> my $l = Apache::Session::Lock::File-&gt;new;
 $l-&gt;clean('/var/lock/sessions', 3600) #remove files older than 1 hour
</pre> <h3>acquire_read_lock</h3>
<p>Will do nothing if write lock is in effect, only set readlock flag to true.</p> <h3>release_read_lock</h3>
<p>Will do nothing if write lock is in effect, only set readlock flag to false.</p> <h3>Win32 and Cygwin</h3>
<p>Windows cannot escalate lock, so all locks will be exclusive.</p>
<p>release_read_lock not supported - it is not used by Apache::Session.</p>
<p>When deleting files, they are not locked (Win32 only).</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
