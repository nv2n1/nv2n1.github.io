---
title: "sem_destroy(3)"
name: "sem_destroy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_destroy/"
description: "sem_destroy – destroy an unnamed semaphore"
---

<p>sem_destroy – destroy an unnamed semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_destroy(sem_t *sem);</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_destroy</b>() destroys the unnamed semaphore at the address pointed to by <i>sem</i>.</p>
<p>Only a semaphore that has been initialized by <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3) should be destroyed using <b>sem_destroy</b>().</p>
<p>Destroying a semaphore that other processes or threads are currently blocked on (in <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3)) produces undefined behavior.</p>
<p>Using a semaphore that has been destroyed produces undefined results, until the semaphore has been reinitialized using <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>sem_destroy</b>() returns 0 on success; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sem</i> is not a valid semaphore.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_destroy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>An unnamed semaphore should be destroyed with <b>sem_destroy</b>() before the memory in which it is located is deallocated. Failure to do this can result in resource leaks on some implementations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
