---

title: "bdflush(2)"
name: "bdflush"
section: "2"
letter: "b"
url: "/docs/linux/man/2-bdflush/"
description: "bdflush – start, flush, or tune buffer-dirty-flush daemon"
---

<p>bdflush – start, flush, or tune buffer-dirty-flush daemon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/kdaemon.h&gt;
int bdflush(int func, long data);</code></pre><h2>DESCRIPTION</h2>
<p>This system call used to turn the calling process into the <i>bdflush</i> daemon, or tune it, or flush the &quot;old buffers&quot;. It then progressively lost all of that functionality.</p>
<p>See <i>fs/buffer.c</i> in the kernel version you're interested in to see what it actually does there.</p> <h2>ERRORS</h2>
<p><b>ENOSYS</b> (this system call is unimplemented)</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>This system call was introduced in Linux 1.1.3, became effectively obsolete in Linux 1.3.50, mostly useless in Linux 2.3.23, entirely useless in Linux 2.5.12, officially deprecated in Linux 2.5.52, and removed outright in Linux 5.15.</p>
<p>Sometimes, if <i>func</i> was even, <i>data</i> actually represented a pointer.</p>
<p>The header and prototype were removed in glibc 2.23.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sync/">sync</a></b>(1), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2)</p>
