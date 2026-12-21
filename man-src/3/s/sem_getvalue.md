---
title: "sem_getvalue(3)"
name: "sem_getvalue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_getvalue/"
description: "sem_getvalue – get the value of a semaphore"
---

<p>sem_getvalue – get the value of a semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_getvalue(sem_t *restrict sem, int *restrict sval);</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_getvalue</b>() places the current value of the semaphore pointed to <i>sem</i> into the integer pointed to by <i>sval</i>.</p>
<p>If one or more processes or threads are blocked waiting to lock the semaphore with <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), POSIX.1 permits two possibilities for the value returned in <i>sval</i>: either 0 is returned; or a negative number whose absolute value is the count of the number of processes and threads currently blocked in <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3). Linux adopts the former behavior.</p> <h2>RETURN VALUE</h2>
<p><b>sem_getvalue</b>() returns 0 on success; on error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>sem</i> is not a valid semaphore. (The glibc implementation currently does not check whether <i>sem</i> is valid.)</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_getvalue ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The value of the semaphore may already have changed by the time <b>sem_getvalue</b>() returns.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
