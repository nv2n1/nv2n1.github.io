---
title: "PR_SET_MM_AUXV(2)"
name: "pr_set_mm_auxv"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_auxv/"
description: "pr_set_mm_auxv – set a new auxiliary vector"
---

<p>PR_SET_MM_AUXV – set a new auxiliary vector</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_AUXV,
          unsigned long addr, unsigned long size, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Set a new auxiliary vector.</p>
<p><i>addr</i> should provide the address of the vector. <i>size</i> is the size of the vector.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is greater than <b>TASK_SIZE</b> (the limit on the size of the user address space for this architecture).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const)</p>
