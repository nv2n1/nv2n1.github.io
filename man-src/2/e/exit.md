---

title: "exit(2)"
name: "exit"
section: "2"
letter: "e"
url: "/docs/linux/man/2-exit/"
description: "exit – terminate the calling thread"
---

<p>exit – terminate the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[noreturn]] long syscall(SYS_exit, int status);</code></pre><h2>DESCRIPTION</h2>
<p><b>exit</b>() terminates the calling thread.</p>
<p>By contrast with <b>_exit</b>(3), the <b>exit</b>() system call terminates only the calling thread, and actions such as reparenting child processes or sending <b>SIGCHLD</b> to the parent process are performed only if this is the last thread in the thread group.</p> <h2>RETURN VALUE</h2>
<p><b>exit</b>() does not return.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-exit_group/">exit_group</a></b>(2), <b>_exit</b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)</p>
