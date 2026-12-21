---

title: "dev_t(3)"
name: "dev_t"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dev_t/"
description: "dev_t – device ID"
---

<p>dev_t – device ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
typedef /* ... */  dev_t;</code></pre><h2>DESCRIPTION</h2>
<p>Used for device IDs. It is an integer type. For further details of this type, see <b><a href="/docs/linux/man/3-makedev/">makedev</a></b>(3).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1988.</p> <h2>NOTES</h2>
<p>The following header also provides this type: <i>&lt;sys/stat.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b>stat</b>(3type)</p>
