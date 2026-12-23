---
title: "_Fork(3)"
name: "_fork"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_fork/"
description: "_fork – create a child process"
---

<p>_Fork – create a child process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t _Fork(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function is equivalent to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), except that fork handlers registered with <b><a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a></b>(3) are not called.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2024.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2)</p>
