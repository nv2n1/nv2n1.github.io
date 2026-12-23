---
title: "llseek(3)"
name: "llseek"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llseek/"
description: "llseek – reposition read/write file offset"
---

<p>llseek – reposition read/write file offset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>[[deprecated]] loff_t llseek(int fd, loff_t offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p>This is not the function you are interested in. Look at <b>_llseek</b>(2) or <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2).</p> <h2>HISTORY</h2>
<p>When users complained about data loss caused by a miscompilation of <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8), glibc 2.1.3 added the link-time warning</p>
<p> <br/> &quot;the `llseek´ function may be dangerous; use `lseek64´ instead.&quot; <br/>
</p>
<p>Since glibc 2.28, this function symbol is no longer available to newly linked applications.</p> <h2>SEE ALSO</h2>
<p><b>_llseek</b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/3-lseek64/">lseek64</a></b>(3)</p>
