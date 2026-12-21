---
title: "raise(3)"
name: "raise"
section: "3"
letter: "r"
url: "/docs/linux/man/3-raise/"
description: "raise – send a signal to the caller"
---

<p>raise – send a signal to the caller</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int raise(int sig);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>raise</b>() function sends a signal to the calling process or thread. In a single-threaded program it is equivalent to</p>

<pre>kill(getpid(), sig);
</pre><p>In a multithreaded program it is equivalent to</p>

<pre>pthread_kill(pthread_self(), sig);
</pre><p>If the signal causes a handler to be called, <b>raise</b>() will return only after the signal handler has returned.</p> <h2>RETURN VALUE</h2>
<p><b>raise</b>() returns 0 on success, and nonzero for failure.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>raise ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p>
<p>Since glibc 2.3.3, <b>raise</b>() is implemented by calling <b><a href="/docs/linux/man/2-tgkill/">tgkill</a></b>(2), if the kernel supports that system call. Older glibc versions implemented <b>raise</b>() using <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
