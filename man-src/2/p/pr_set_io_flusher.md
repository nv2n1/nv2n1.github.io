---
title: "PR_SET_IO_FLUSHER(2)"
name: "pr_set_io_flusher"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_io_flusher/"
description: "pr_set_io_flusher – change the IO_FLUSHER state"
---

<p>PR_SET_IO_FLUSHER – change the IO_FLUSHER state</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_IO_FLUSHER, long state, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>If a user process is involved in the block layer or filesystem I/O path, and can allocate memory while processing I/O requests it must set <i>state</i> to 1. This will put the process in the IO_FLUSHER state, which allows it special treatment to make progress when allocating memory. If <i>state</i> is 0, the process will clear the IO_FLUSHER state, and the default behavior will be used.</p>
<p>The calling process must have the <b>CAP_SYS_RESOURCE</b> capability.</p>
<p>The IO_FLUSHER state is inherited by a child process created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>Examples of IO_FLUSHER applications are FUSE daemons, SCSI device emulation daemons, and daemons that perform error handling like multipath path recovery applications.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>state</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.6.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_io_flusher/">PR_GET_IO_FLUSHER</a></b>(2const)</p>
