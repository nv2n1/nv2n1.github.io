---
title: "sem_overview(7)"
name: "sem_overview"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sem_overview/"
description: "sem_overview – overview of POSIX semaphores"
---

<p>sem_overview – overview of POSIX semaphores</p> <h2>DESCRIPTION</h2>
<p>POSIX semaphores allow processes and threads to synchronize their actions.</p>
<p>A semaphore is an integer whose value is never allowed to fall below zero. Two operations can be performed on semaphores: increment the semaphore value by one (<b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3)); and decrement the semaphore value by one (<b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3)). If the value of a semaphore is currently zero, then a <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3) operation will block until the value becomes greater than zero.</p>
<p>POSIX semaphores come in two forms: named semaphores and unnamed semaphores.</p>
<dl> 
<dt><b>Named semaphores</b></dt> 
<dd>A named semaphore is identified by a name of the form <i>/somename</i>; that is, a null-terminated string of up to <b>NAME_MAX</b><i>-4</i> (i.e., 251) characters consisting of an initial slash, followed by one or more characters, none of which are slashes. Two processes can operate on the same named semaphore by passing the same name to <b><a href="/docs/linux/man/3-sem_open/">sem_open</a></b>(3).</dd>
<dd>The <b><a href="/docs/linux/man/3-sem_open/">sem_open</a></b>(3) function creates a new named semaphore or opens an existing named semaphore. After the semaphore has been opened, it can be operated on using <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3) and <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3). When a process has finished using the semaphore, it can use <b><a href="/docs/linux/man/3-sem_close/">sem_close</a></b>(3) to close the semaphore. When all processes have finished using the semaphore, it can be removed from the system using <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3).</dd></dl>
<dl> 
<dt><b>Unnamed semaphores (memory-based semaphores)</b></dt> 
<dd>An unnamed semaphore does not have a name. Instead the semaphore is placed in a region of memory that is shared between multiple threads (a <i>thread-shared semaphore</i>) or processes (a <i>process-shared semaphore</i>). A thread-shared semaphore is placed in an area of memory shared between the threads of a process, for example, a global variable. A process-shared semaphore must be placed in a shared memory region (e.g., a System V shared memory segment created using <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), or a POSIX shared memory object built created using <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3)).</dd>
<dd>Before being used, an unnamed semaphore must be initialized using <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3). It can then be operated on using <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3) and <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3). When the semaphore is no longer required, and before the memory in which it is located is deallocated, the semaphore should be destroyed using <b><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a></b>(3).</dd></dl>
<p>The remainder of this section describes some specific details of the Linux implementation of POSIX semaphores.</p> <h3>Versions</h3>
<p>Before Linux 2.6, Linux supported only unnamed, thread-shared semaphores. On a system with Linux 2.6 and a glibc that provides the NPTL threading implementation, a complete implementation of POSIX semaphores is provided.</p> <h3>Persistence</h3>
<p>POSIX named semaphores have kernel persistence: if not removed by <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3), a semaphore will exist until the system is shut down.</p> <h3>Linking</h3>
<p>Programs using the POSIX semaphores API must be compiled with <i>cc -pthread</i> to link against the real-time library, <i>librt</i>.</p> <h3>Accessing named semaphores via the filesystem</h3>
<p>On Linux, named semaphores are created in a virtual filesystem, normally mounted under <i>/dev/shm</i>, with names of the form <i>sem.</i>somename. (This is the reason that semaphore names are limited to <b>NAME_MAX</b><i>-4</i> rather than <b>NAME_MAX</b> characters.)</p>
<p>Since Linux 2.6.19, ACLs can be placed on files under this directory, to control object permissions on a per-user and per-group basis.</p> <h2>NOTES</h2>
<p>System V semaphores (<b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), etc.) are an older semaphore API. POSIX semaphores provide a simpler, and better designed interface than System V semaphores; on the other hand POSIX semaphores are less widely available (especially on older systems) than System V semaphores.</p> <h2>EXAMPLES</h2>
<p>An example of the use of various POSIX semaphore functions is shown in <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sem_close/">sem_close</a></b>(3), <b><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a></b>(3), <b><a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a></b>(3), <b><a href="/docs/linux/man/3-sem_init/">sem_init</a></b>(3), <b><a href="/docs/linux/man/3-sem_open/">sem_open</a></b>(3), <b><a href="/docs/linux/man/3-sem_post/">sem_post</a></b>(3), <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3), <b><a href="/docs/linux/man/3-sem_wait/">sem_wait</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-shm_overview/">shm_overview</a></b>(7)</p>
