---

title: "getegid32(2)"
name: "getegid32"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getegid32/"
description: "getgid, getegid – get group identity"
---

<p>getgid, getegid – get group identity</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
gid_t getgid(void);
gid_t getegid(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>getgid</b>() returns the real group ID of the calling process.</p>
<p><b>getegid</b>() returns the effective group ID of the calling process.</p> <h2>ERRORS</h2>
<p>These functions are always successful and never modify <i>errno</i>.</p> <h2>VERSIONS</h2>
<p>On Alpha, instead of a pair of <b>getgid</b>() and <b>getegid</b>() system calls, a single <b>getxgid</b>() system call is provided, which returns a pair of real and effective GIDs. The glibc <b>getgid</b>() and <b>getegid</b>() wrapper functions transparently deal with this. See <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) for details regarding register mapping.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, POSIX.1-1988.</p>
<p>The original Linux <b>getgid</b>() and <b>getegid</b>() system calls supported only 16-bit group IDs. Subsequently, Linux 2.4 added <b>getgid32</b>() and <b>getegid32</b>(), supporting 32-bit IDs. The glibc <b>getgid</b>() and <b>getegid</b>() wrapper functions transparently deal with the variations across kernel versions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getresgid/">getresgid</a></b>(2), <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/2-setregid/">setregid</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
