---
title: "issetugid(2)"
name: "issetugid"
section: "2"
letter: "i"
url: "/docs/linux/man/2-issetugid/"
description: "issetugid – is current process tainted by uid or gid changes"
---

<p><code>issetugid</code> – is current process tainted by uid or gid changes</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
issetugid(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>issetugid</code>() system call returns 1 if the process environment or memory address space is considered “tainted”, and returns 0 otherwise.</p>
<p>A process is tainted if it was created as a result of an <a href="/docs/linux/man/2-execve/">execve</a>(2) system call which had either of the setuid or setgid bits set (and extra privileges were given as a result) or if it has changed any of its real, effective or saved user or group ID's since it began execution.</p>
<p>This system call exists so that library routines (eg: libc, libtermcap) can reliably determine if it is safe to use information that was obtained from the user, in particular the results from <a href="/docs/linux/man/3-getenv/">getenv</a>(3) should be viewed with suspicion if it is used to control operation.</p>
<p>A “tainted” status is inherited by child processes as a result of the <a href="/docs/linux/man/2-fork/">fork</a>(2) system call (or other library code that calls fork, such as <a href="/docs/linux/man/3-popen/">popen</a>(3)).</p>
<p>It is assumed that a program that clears all privileges as it prepares to execute another will also reset the environment, hence the “tainted” status will not be passed on. This is important for programs such as <a href="/docs/linux/man/1-su/">su</a>(1) which begin setuid but need to be able to create an untainted process.</p> <h2>ERRORS</h2>
<p>The <code>issetugid</code>() system call is always successful, and no return value is reserved to indicate an error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-setegid/">setegid</a>(2), <a href="/docs/linux/man/2-seteuid/">seteuid</a>(2), <a href="/docs/linux/man/2-setgid/">setgid</a>(2), <a href="/docs/linux/man/2-setregid/">setregid</a>(2), <a href="/docs/linux/man/2-setreuid/">setreuid</a>(2), <a href="/docs/linux/man/2-setuid/">setuid</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>issetugid</code>() system call first appeared in OpenBSD 2.0 and was also implemented in FreeBSD 3.0.</p>
