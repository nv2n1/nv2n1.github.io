---
title: "sem_post(3)"
name: "sem_post"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_post/"
description: "sem_post – unlock a semaphore"
---

<p>sem_post – unlock a semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_post(sem_t *sem);</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_post</b>() increments (unlocks) the semaphore pointed to by <i>sem</i>. If the semaphore's value consequently becomes greater than zero, then another process or thread blocked in a <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3) call will be woken up and proceed to lock the semaphore.</p> <h2>RETURN VALUE</h2>
<p><b>sem_post</b>() returns 0 on success; on error, the value of the semaphore is left unchanged, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sem</i> is not a valid semaphore.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The value would exceed <b>SEM_VALUE_MAX</b>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_post ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p><b>sem_post</b>() is async-signal-safe: it may be safely called within a signal handler.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3) and <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7), <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7)</p>
