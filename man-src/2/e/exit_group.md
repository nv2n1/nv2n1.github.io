---

title: "exit_group(2)"
name: "exit_group"
section: "2"
letter: "e"
url: "/docs/linux/man/2-exit_group/"
description: "exit_group – exit all threads in a process"
---

<p>exit_group – exit all threads in a process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;       /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[noreturn]] void syscall(SYS_exit_group, int status);</code></pre><p>Note: glibc provides no wrapper for exit_group(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>This system call terminates all threads in the calling process's thread group.</p> <h2>RETURN VALUE</h2>
<p>This system call does not return.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.35.</p> <h2>NOTES</h2>
<p>Since glibc 2.3, this is the system call invoked when the <b>_exit</b>(3) wrapper function is called.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-exit/">exit</a></b>(2), <b>_exit</b>(3)</p>
