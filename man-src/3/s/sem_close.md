---
title: "sem_close(3)"
name: "sem_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_close/"
description: "sem_close – close a named semaphore"
---

<p>sem_close – close a named semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_close(sem_t *sem);</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_close</b>() closes the named semaphore referred to by <i>sem</i>, allowing any resources that the system has allocated to the calling process for this semaphore to be freed.</p> <h2>RETURN VALUE</h2>
<p>On success <b>sem_close</b>() returns 0; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sem</i> is not a valid semaphore.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_close ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>All open named semaphores are automatically closed on process termination, or upon <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3), <b><a href="/docs/linux/man/3-sem_open/">sem_open</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
