---
title: "sem_init(3)"
name: "sem_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sem_init/"
description: "sem_init – initialize an unnamed semaphore"
---

<p>sem_init – initialize an unnamed semaphore</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;semaphore.h&gt;
int sem_init(sem_t *sem, int pshared, unsigned int value);</code></pre><h2>DESCRIPTION</h2>
<p><b>sem_init</b>() initializes the unnamed semaphore at the address pointed to by <i>sem</i>. The <i>value</i> argument specifies the initial value for the semaphore.</p>
<p>The <i>pshared</i> argument indicates whether this semaphore is to be shared between the threads of a process, or between processes.</p>
<p>If <i>pshared</i> has the value 0, then the semaphore is shared between the threads of a process, and should be located at some address that is visible to all threads (e.g., a global variable, or a variable allocated dynamically on the heap).</p>
<p>If <i>pshared</i> is nonzero, then the semaphore is shared between processes, and should be located in a region of shared memory (see <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), and <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)). (Since a child created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits its parent's memory mappings, it can also access the semaphore.) Any process that can access the shared memory region can operate on the semaphore using <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), and so on.</p>
<p>Initializing a semaphore that has already been initialized results in undefined behavior.</p> <h2>RETURN VALUE</h2>
<p><b>sem_init</b>() returns 0 on success; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>value</i> exceeds <b>SEM_VALUE_MAX</b>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><i>pshared</i> is nonzero, but the system does not support process-shared semaphores (see <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sem_init ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>Bizarrely, POSIX.1-2001 does not specify the value that should be returned by a successful call to <b>sem_init</b>(). POSIX.1-2008 rectifies this, specifying the zero return on success.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3) and <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
