---

title: "pause(2)"
name: "pause"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pause/"
description: "pause – wait for signal"
---

<p>pause – wait for signal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int pause(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>pause</b>() causes the calling process (or thread) to sleep until a signal is delivered that either terminates the process or causes the invocation of a signal-catching function.</p> <h2>RETURN VALUE</h2>
<p><b>pause</b>() returns only when a signal was caught and the signal-catching function returned. In this case, <b>pause</b>() returns -1, and <i>errno</i> is set to <b>EINTR</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>a signal was caught and the signal-catching function returned.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2)</p>
