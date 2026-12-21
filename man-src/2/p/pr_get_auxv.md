---
title: "PR_GET_AUXV(2)"
name: "pr_get_auxv"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_auxv/"
description: "PR_GET_AUXV – get the auxiliary vector"
---

<p>PR_GET_AUXV – get the auxiliary vector</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(size_t size;
          PR_GET_AUXV, void auxv[size], unsigned long size, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Get the auxiliary vector (auxv) into the buffer pointed to by <i>auxv</i>, whose size is given by <i>size</i>.</p>
<p>If the buffer is not long enough for the full auxiliary vector, the copy will be truncated.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the full size of the auxiliary vector. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>auxv</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
