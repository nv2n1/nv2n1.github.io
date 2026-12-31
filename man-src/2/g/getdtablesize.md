---

title: "getdtablesize(2)"
name: "getdtablesize"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getdtablesize/"
description: "getdtablesize – get file descriptor limit"
---

<p><code>getdtablesize</code> – get file descriptor limit</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
getdtablesize(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getdtablesize</code>() system call returns the maximum number of file descriptors that the current process may open. The maximum file descriptor number that the system may assign is the return value minus one. Existing file descriptor numbers may be higher if the limit was lowered after they were opened.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-close/">close</a>(2), closefrom(2), <a href="/docs/linux/man/2-dup/">dup</a>(2), <a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2), <a href="/docs/linux/man/3-sysconf/">sysconf</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>getdtablesize</code>() system call appeared in 4.2BSD.</p>
