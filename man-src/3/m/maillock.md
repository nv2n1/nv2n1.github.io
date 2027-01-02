---
title: "maillock(3)"
name: "maillock"
section: "3"
letter: "m"
url: "/docs/linux/man/3-maillock/"
description: "maillock, mailunlock, touchlock – manage mailbox lockfiles"
---

<p>maillock, mailunlock, touchlock – manage mailbox lockfiles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;maillock.h&gt;</code></pre><p>cc [ flag ... ] file ... -llockfile [ library ]</p><pre><code>int maillock( const char *user, int retrycnt );
void mailunlock( void );
void touchlock( void );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>maillock</b> function tries to create a lockfile for the users mailbox in an NFS-safe (or resistant) way. The algorithm is documented in <b>lockfile_create</b>(3)<b>.</b></p>
<p>The mailbox is typically located in <b>/var/mail.</b> The name of the lockfile then becomes <b>/var/mail/USERNAME.lock.</b> If the environment variable <i>$MAIL</i> is set, and it ends with the same username as the username passed to <b>maillock</b>(), then that file is taken as the mailbox to lock instead.</p>
<p>There is no good way to see if a lockfile is stale. Therefore if the lockfile is older then 5 minutes, it will be removed. That is why the <b>touchlock</b> function is provided: while holding the lock, it needs to be refreshed regulary (every minute or so) by calling <b>touchlock () .</b></p>
<p>Finally the <b>mailunlock</b> function removes the lockfile.</p>
 <h2>RETURN VALUES</h2>
<p><b>maillock</b> returns one of the following status codes:</p>
<pre>   #define L_SUCCESS   0    /* Lockfile created                     */
   #define L_NAMELEN   1    /* Recipient name too long (&gt; 13 chars) */
   #define L_TMPLOCK   2    /* Error creating tmp lockfile          */
   #define L_TMPWRITE  3    /* Can't write pid int tmp lockfile     */
   #define L_MAXTRYS   4    /* Failed after max. number of attempts */
   #define L_ERROR     5    /* Unknown error; check errno           */
   #define L_RMSTALE   8    /* Failed to remove stale lockfile       */</pre>
 <h2>NOTES</h2>
<p>These functions are not thread safe. If you need thread safe functions, or you need to lock other mailbox (like) files that are not in the standard location, use <b>lockfile_create</b>(3) instead.</p>
<p>These functions call <b>lockfile_create</b>(3) to do the work. That function might spawn a set group-id executable to do the actual locking if the current process doesn't have enough priviliges.</p>
<p>There are some issues with flushing the kernels attribute cache if you are using NFS - see the <i>lockfile_create(3)</i> manpage.</p> <h2>FILES</h2>
<p>/var/mail/user.lock, <br/> /usr/lib/liblockfile.so.1</p>
 <h2>AUTHOR</h2>
<p>Miquel van Smoorenburg</p>
 <h2>SEE ALSO</h2>
<p><b>lockfile_create</b>(3), <b>lockfile_touch</b> (3), <b>lockfile_remove</b>(3)</p>
