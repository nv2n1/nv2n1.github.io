---

title: "geteuid32(2)"
name: "geteuid32"
section: "2"
letter: "g"
url: "/docs/linux/man/2-geteuid32/"
description: "getuid, geteuid – get user identity"
---

<p>getuid, geteuid – get user identity</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
uid_t getuid(void);
uid_t geteuid(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>getuid</b>() returns the real user ID of the calling process.</p>
<p><b>geteuid</b>() returns the effective user ID of the calling process.</p> <h2>ERRORS</h2>
<p>These functions are always successful and never modify <i>errno</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, POSIX.1-1988.</p>
<p>In UNIX V6 the <b>getuid</b>() call returned <i>(euid &lt;&lt; 8) + uid</i>. UNIX V7 introduced separate calls <b>getuid</b>() and <b>geteuid</b>().</p>
<p>The original Linux <b>getuid</b>() and <b>geteuid</b>() system calls supported only 16-bit user IDs. Subsequently, Linux 2.4 added <b>getuid32</b>() and <b>geteuid32</b>(), supporting 32-bit IDs. The glibc <b>getuid</b>() and <b>geteuid</b>() wrapper functions transparently deal with the variations across kernel versions.</p>
<p>On Alpha, instead of a pair of <b>getuid</b>() and <b>geteuid</b>() system calls, a single <b>getxuid</b>() system call is provided, which returns a pair of real and effective UIDs. The glibc <b>getuid</b>() and <b>geteuid</b>() wrapper functions transparently deal with this. See <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) for details regarding register mapping.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getresuid/">getresuid</a></b>(2), <b><a href="/docs/linux/man/2-setreuid/">setreuid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
