---
title: "with-lock-ex(1)"
name: "with-lock-ex"
section: "1"
letter: "w"
url: "/docs/linux/man/1-with-lock-ex/"
description: "with-lock-ex – file locker"
---

<p>with-lock-ex – file locker</p> <h2>SYNOPSIS</h2>
<pre><code>with-lock-ex -w|-q|-f lockfile command args ...</code></pre><h2>DESCRIPTION</h2>
<p>with-lock-ex will open and lock the lockfile for writing and then feed the remainder of its arguments to <b>exec</b>(2); when that process terminates the fd will be closed and the file unlocked automatically by the kernel.</p>
<p>If the file does not exist it is created, with permissions <b>rw</b> for each user class for which the umask has <b>w</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>Wait for the lock to be available.</dd> 
<dt><b>-f</b></dt> 
<dd>Fail (printing a message to stderr and exiting 255) if the lock cannot be acquired immediately because another process has it.</dd> 
<dt><b>-q</b></dt> 
<dd>Silently do nothing (ie, exit 0 instead of executing the specified process) if the lock cannot be acquired immediately because another process has it.</dd>
</dl> <h2>STALE LOCKS</h2>
<p>The locking protocol used does not suffer from stale locks. If the lock cannot be acquired, one or more running processes must currently hold the lock; if the lock needs to be freed those processes should be killed.</p>
<p>Under no circumstances should `stale lock cleaner' cron jobs, or the like, be instituted. In systems where a great many locks may exist, old lockfiles may be removed from cron but only if each lock is acquired before the lockfile is removed, for example with</p>
<dl> 
 
<dd><b>with-lock-ex -q</b> <i>lockfile</i> <b>rm</b> <i>lockfile</i></dd>
</dl> <h2>DEADLOCKS</h2>
<p>There is no deadlock detection. In a system with several locks, a lock hierarchy should be established, such that for every pair of locks <i>A</i> and <i>B</i> which a process might lock simultaneously, either <i>A</i>&gt;<i>B</i> or <i>B</i>&gt;<i>A</i> where the relation &gt; is transitive and noncyclic.</p>
<p>Then, for any two locks <i>X</i> and <i>Y</i> with <i>X</i>&gt;<i>Y</i> it is forbidden to acquire <i>X</i> while holding <i>Y</i>. Instead, acquire <i>X</i> first, or release <i>Y</i> before (re)acquiring <i>X</i> and <i>Y</i> in that order.</p>
<p>(There are more complicated ways of avoiding deadlocks, but a lock hierarchy is simple to understand and implement. If it does not meet your needs, consult the literature.)</p> <h2>LOCKING PROTOCOL</h2>
<p>The locking protocol used by <b>with-lock-ex</b> is as follows:</p>
<p>The lock is held by a process (or group of processes) which holds an fcntl exclusive lock on the first byte of the plain file which has the specified name. A holder of the lock (and only a holder of the lock) may delete the file or change the inode to which the name refers, and as soon as it does so it ceases to hold the lock.</p>
<p>Any process may create the file if it does not exist. There is no need for the file to contain any actual data. Indeed, actually using the file for data storage is strongly disrecommended, as this will foreclose most strategies for reliable update. Use a separate lockfile instead.</p>
<p>Ability to obtain the lock corresponds to write permission on the file (and of course permission to create the file, if it does not already exist). However, processes with only read permission on the file can prevent the lock being acquired at all; therefore lockfiles should not usually be world-readable.</p>
<p>When a (group of) processes wishes to acquire the lock, it should open the file (with <b>O_CREAT</b>) and lock it with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) <b>F_RWLCK</b>, operation <b>F_SETLK</b> or <b>F_SETLKW</b>. If this succeeds it should fstat the file descriptor it has, and the file by its path. If the device and inode match then the lock has been acquired and remains acquired until that group of processes changes which file the name refers to, deletes the file, or releases the fcntl lock. If they do not then another process acquired the lock and deleted the file in the meantime; you must now close your filedescriptor and start again. <b>with-lock-ex</b> follows this specification.</p>
<p>Note that <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) is a different kind of lock to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). <b>with-lock-ex</b> uses <b>fcntl</b>.</p> <h2>AUTHOR</h2>
<p>This Manual page was written by Matthew Vernon &lt;matthew@debian.org&gt; and enhanced by Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;, in 2003, but may be used by anyone.</p> <h2>COPYRIGHT</h2>
<p>with-lock-ex was written by Ian Jackson &lt;ian@chiark.greenend.org.uk&gt; in 1993, 1994, 1995, 1996, 1998, 1999. He has placed it in the public domain.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2)</p>
