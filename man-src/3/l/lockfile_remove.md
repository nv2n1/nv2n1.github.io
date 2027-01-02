---
title: "lockfile_remove(3)"
name: "lockfile_remove"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lockfile_remove/"
description: "lockfile_create, lockfile_remove, lockfile_touch, lockfile_check – manage lockfiles"
---

<p>lockfile_create, lockfile_remove, lockfile_touch, lockfile_check – manage lockfiles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lockfile.h&gt;</code></pre><p>cc [ flag ... ] file ... -llockfile [ library ]</p><pre><code>int lockfile_create( const char *lockfile, int retrycnt, int flags [, struct lockargs args ] );
int lockfile_remove( const char *lockfile );
int lockfile_touch( const char *lockfile );
int lockfile_check( const char *lockfile, int flags );</code></pre><h2>DESCRIPTION</h2>
<p>Functions to handle lockfiles in an NFS safe way.</p> <h3>lockfile_create</h3>
<p>The <b>lockfile_create</b> function creates a lockfile in an NFS safe way.</p>
<p>If flags is set to <b>L_PID</b> or <b>L_PPID</b> then lockfile_create will not only check for an existing lockfile, but it will read the contents as well to see if it contains a process id in ASCII. If so, the lockfile is only valid if that process still exists. Otherwise, a lockfile older than 5 minutes is considered to be stale.</p>
<p>When creating a lockfile, if <b>L_PID</b> is set in flags, then the current process' PID will be written to the lockfile. Sometimes it can be useful to use the parent's PID instead (for example, the <b>dotlockfile</b> command uses that). In such cases you can use the <b>L_PPID</b> flag instead.</p> <h3>lockfile_touch</h3>
<p>If the lockfile is on a shared filesystem, it might have been created by a process on a remote host. So the L_PID or L_PPID method of deciding if a lockfile is still valid or stale is incorrect and must not be used. If you are holding a lock longer than 5 minutes, a call to <b>lockfile_create</b> by another process will consider the lock stale and remove it. To prevent this, call <b>lockfile_touch</b> to refresh the lockfile at a regular interval (every minute or so).</p> <h3>lockfile_check</h3>
<p>This function checks if a valid lockfile is already present without trying to create a new lockfile.</p> <h3>lockfile_remove</h3>
<p>Removes the lockfile.</p>
 <h2>RETURN VALUES</h2>
<p><b>lockfile_create</b> returns one of the following status codes:</p>
<pre>   #define L_SUCCESS   0    /* Lockfile created                      */
   #define L_TMPLOCK   2    /* Error creating tmp lockfile           */
   #define L_TMPWRITE  3    /* Can't write pid int tmp lockfile      */
   #define L_MAXTRYS   4    /* Failed after max. number of attempts  */
   #define L_ERROR     5    /* Unknown error; check errno            */
   #define L_ORPHANED  7    /* Called with L_PPID but parent is gone */
   #define L_RMSTALE   8    /* Failed to remove stale lockfile       */</pre>
<p><b>lockfile_check</b> returns 0 if a valid lockfile is present. If no lockfile or no valid lockfile is present, -1 is returned.</p>
<p><b>lockfile_touch</b> and <b>lockfile_remove</b> return 0 on success. On failure -1 is returned and <i>errno</i> is set appropriately. It is not an error to lockfile_remove() a non-existing lockfile.</p>
 <h2>ALGORITHM</h2>
<p>The algorithm that is used to create a lockfile in an atomic way, even over NFS, is as follows:</p>
<dl> 
<dt>1</dt> 
<dd>A unique file is created. In printf format, the name of the file is .lk%05d%x%s. The first argument (%05d) is the current process id. The second argument (%x) consists of the 4 minor bits of the value returned by <i><a href="/docs/linux/man/2-time/">time</a></i>(2). The last argument is the system hostname.  </dd> 
<dt>2</dt> 
<dd>Then the lockfile is created using <i><a href="/docs/linux/man/2-link/">link</a></i>(2). The return value of <i>link</i> is ignored.  </dd> 
<dt>3</dt> 
<dd>Now the lockfile is <i>stat</i>()ed. If the stat fails, we go to step <i>6</i>.  </dd> 
<dt>4</dt> 
<dd>The <i>stat</i> value of the lockfile is compared with that of the temporary file. If they are the same, we have the lock. The temporary file is deleted and a value of 0 (success) is returned to the caller.  </dd> 
<dt>5</dt> 
<dd>A check is made to see if the existing lockfile is a valid one. If it isn't valid, the stale lockfile is deleted.  </dd> 
<dt>6</dt> 
<dd>Before retrying, we sleep for <i>n</i> seconds. <i>n</i> is initially 5 seconds, but after every retry 5 extra seconds is added up to a maximum of 60 seconds (an incremental backoff). Then we go to step <i>2</i> up to <i>retries</i> times.</dd>
</dl> <h2>REMOTE FILE SYSTEMS AND THE KERNEL ATTRIBUTE CACHE</h2>
<p>These functions do not lock a file - they <i>generate</i> a <i>lockfile</i>. However in a lot of cases, such as Unix mailboxes, all concerned programs accessing the mailboxes agree on the fact that the presence of &lt;filename&gt;.lock means that &lt;filename&gt; is locked.</p>
<p>If you are using <b>lockfile_create</b> to create a lock on a file that resides on a remote server, and you already have that file open, you need to flush the NFS attribute cache after locking. This is needed to prevent the following scenario:</p>

<dl> 
<dt>o</dt> 
<dd>open /var/mail/USERNAME</dd> 
<dt>o</dt> 
<dd>attributes, such as size, inode, etc are now cached in the kernel!</dd> 
<dt>o</dt> 
<dd>meanwhile, another remote system appends data to /var/mail/USERNAME</dd> 
<dt>o</dt> 
<dd>grab lock using lockfile_create()</dd> 
<dt>o</dt> 
<dd>seek to end of file</dd> 
<dt>o</dt> 
<dd>write data</dd>
</dl>
<p>Now the end of the file really isn't the end of the file - the kernel cached the attributes on open, and st_size is not the end of the file anymore. So after locking the file, you need to tell the kernel to flush the NFS file attribute cache.</p>
<p>The only <i>portable</i> way to do this is the POSIX <i>fcntl()</i> file locking primitives - locking a file using <i>fcntl()</i> has the fortunate side-effect of invalidating the NFS file attribute cache of the kernel.</p>
<p><b>lockfile_create()</b> cannot do this for you for two reasons. One, it just creates a lockfile- it doesn't know which file you are actually trying to lock! Two, even if it could deduce the file you're locking from the filename, by just opening and closing it, it would invalidate any existing POSIX locks the program might already have on that file (yes, POSIX locking semantics are insane!).</p>
<p>So basically what you need to do is something like this:</p>
<pre>  fd = open(&quot;/var/mail/USER&quot;);
  .. program code ..
  lockfile_create(&quot;/var/mail/USER.lock&quot;, x, y);
  /* Invalidate NFS attribute cache using POSIX locks */
  if (lockf(fd, F_TLOCK, 0) == 0) lockf(fd, F_ULOCK, 0);</pre>
<p>You have to be careful with this if you're putting this in an existing program that might already be using fcntl(), flock() or lockf() locking- you might invalidate existing locks.</p>

<p>There is also a non-portable way. A lot of NFS operations return the updated attributes - and the Linux kernel actually uses these to update the attribute cache. One of these operations is <b><a href="/docs/linux/man/2-chmod/">chmod</a>(2).</b></p>
<p>So stat()ing a file and then chmod()ing it to st.st_mode will not actually change the file, nor will it interfere with any locks on the file, but it will invalidate the attribute cache. The equivalent to use from a shell script would be</p>
<pre>  chmod u=u /var/mail/USER</pre>
 <h2>PERMISSIONS</h2>
<p>If you are on a system that has a mail spool directory that is only writable by a special group (usually &quot;mail&quot;) you cannot create a lockfile directly in the mailspool directory without special permissions.</p>
<p>Lockfile_create and lockfile_remove check if the lockfile ends in $USERNAME.lock, and if the directory the lockfile is writable by group &quot;mail&quot;. If so, an external set group-id mail executable (<i><a href="/docs/linux/man/1-dotlockfile/">dotlockfile</a></i>(1) ) is spawned to do the actual locking / unlocking.</p>
 <h2>FILES</h2>
<p>/usr/lib/liblockfile.so.1</p>
 <h2>AUTHOR</h2>
<p>Miquel van Smoorenburg</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dotlockfile/">dotlockfile</a></b>(1), <b>maillock</b>(3), <b>touchlock</b> (3), <b>mailunlock</b>(3)</p>
