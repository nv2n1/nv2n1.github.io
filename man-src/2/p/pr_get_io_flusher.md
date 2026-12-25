---
title: "PR_GET_IO_FLUSHER(2)"
name: "pr_get_io_flusher"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_io_flusher/"
description: "pr_get_io_flusher – get the IO_FLUSHER state"
---

<p>PR_GET_IO_FLUSHER – get the IO_FLUSHER state</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_IO_FLUSHER, 0L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Return the IO_FLUSHER state of the caller. A value of 1 indicates that the caller is in the IO_FLUSHER state; 0 indicates that the caller is not in the IO_FLUSHER state.</p>
<p>The calling process must have the <b>CAP_SYS_RESOURCE</b> capability.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the boolean value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.6.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_io_flusher/">PR_SET_IO_FLUSHER</a></b>(2const)</p>
