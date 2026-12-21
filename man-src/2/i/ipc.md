---

title: "ipc(2)"
name: "ipc"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipc/"
description: "ipc – System V IPC system calls"
---

<p>ipc – System V IPC system calls</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/ipc.h&gt;        /* Definition of needed constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_ipc, unsigned int call, int first,
            unsigned long second, unsigned long third, void *ptr,
            long fifth);</code></pre><p>Note: glibc provides no wrapper for ipc(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>ipc</b>() is a common kernel entry point for the System V IPC calls for messages, semaphores, and shared memory. <i>call</i> determines which IPC function to invoke; the other arguments are passed through to the appropriate call.</p>
<p>User-space programs should call the appropriate functions by their usual names. Only standard library implementors and kernel hackers need to know about <b>ipc</b>().</p> <h2>VERSIONS</h2>
<p>On some architectures —for example x86-64 and ARM— there is no <b>ipc</b>() system call; instead, <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), and so on really are implemented as separate system calls.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/2-semtimedop/">semtimedop</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>
