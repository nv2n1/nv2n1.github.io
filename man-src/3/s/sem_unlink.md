---
title: "sem_unlink(3)"
name: "sem_unlink"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_unlink/"
description: "sem_unlink – remove a named semaphore"
---

<p>sem_unlink – remove a named semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_unlink(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_unlink</b>() removes the named semaphore referred to by <i>name</i>. The semaphore name is removed immediately. The semaphore is destroyed once all other processes that have the semaphore open close it.</p> <h2>RETURN VALUE</h2>
<p>On success <b>sem_unlink</b>() returns 0; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The caller does not have permission to unlink this semaphore.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>name</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>There is no semaphore with the given <i>name</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_unlink ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3), <b><a href="/docs/linux/man/3-sem_open/">sem_open</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
