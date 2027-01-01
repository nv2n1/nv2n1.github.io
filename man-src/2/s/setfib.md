---
title: "setfib(2)"
name: "setfib"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setfib/"
description: "setfib – set the default FIB (routing table) for the calling process"
---

<p><code>setfib</code> – set the default FIB (routing table) for the calling process</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int
setfib(int fib);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>setfib</code>() system call sets the associated fib for all sockets opened subsequent to the call, to be that of the argument <var>fib</var>. The <var>fib</var> argument must be greater than or equal to 0 and less than the current system maximum which may be retrieved by the <var>net.fibs</var> sysctl. The system maximum is set in the kernel configuration file with</p>
<p><code>options ROUTETABLES=</code><i>N</i></p>
<p>or in /boot/loader.conf with</p>

<p><code>net.fibs=&quot;<i>N</i>&quot;</code></p>
<p>where <i>N</i> is an integer. This maximum is capped at 65536 due to the implementation storing the fib number in a 16-bit field in the mbuf(9) packet header, however it is not suggested that one use such a large number as memory is allocated for every FIB regardless of whether it is used, and there are places where all FIBs are iterated over.</p>
<p>The default fib of the process will be applied to all protocol families that support multiple fibs, and ignored by those that do not. The default fib for a process may be overridden for a socket with the use of the <code>SO_SETFIB</code> socket option.</p> <h2>RETURN VALUES</h2>
<p>The <code>setfib</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>setfib</code>() system call will fail and no action will be taken and return <code>EINVAL</code> if the <var>fib</var> argument is greater than the current system maximum.</p> <h2>SEE ALSO</h2>
<p>setfib(1), <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>setfib</code>() system call is a FreeBSD extension however similar extensions have been added to many other UNIX style kernels.</p> <h2>HISTORY</h2>
<p>The <code>setfib</code>() function appeared in FreeBSD 7.1.</p>
