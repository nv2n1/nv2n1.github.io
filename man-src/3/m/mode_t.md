---
title: "mode_t(3)"
name: "mode_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mode_t/"
description: "mode_t – file attributes"
---

<p>mode_t – file attributes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
typedef /* ... */ mode_t;</code></pre><h2>DESCRIPTION</h2>
<p>Used for some file attributes (e.g., file mode). It is an integer type.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1988.</p> <h2>NOTES</h2>
<p>The following headers also provide this type: <i>&lt;fcntl.h&gt;</i>, <i>&lt;ndbm.h&gt;</i>, <i>&lt;spawn.h&gt;</i>, <i>&lt;sys/ipc.h&gt;</i>, <i>&lt;sys/mman.h&gt;</i>, and <i>&lt;sys/stat.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), <b>stat</b>(3type)</p>
