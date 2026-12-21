---
title: "PR_SET_MM_START_CODE(2)"
name: "pr_set_mm_start_code"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_start_code/"
description: "PR_SET_MM_START_CODE, PR_SET_MM_END_CODE – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM_START_CODE, PR_SET_MM_END_CODE – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_START_CODE, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_END_CODE, unsigned long addr, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>PR_SET_MM_START_CODE</b></dt> 
<dd>Set the address above which the program text can run. The corresponding memory area must be readable and executable, but not writable or shareable (see <b><a href="/docs/linux/man/2-mprotect/">mprotect</a></b>(2) and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) for more information).</dd> 
<dt><b>PR_SET_MM_END_CODE</b></dt> 
<dd>Set the address below which the program text can run. The corresponding memory area must be readable and executable, but not writable or shareable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is greater than <b>TASK_SIZE</b> (the limit on the size of the user address space for this architecture).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The permissions of the corresponding memory area are not as required.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
