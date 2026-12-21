---
title: "PR_SET_MM_START_DATA(2)"
name: "pr_set_mm_start_data"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_start_data/"
description: "PR_SET_MM_START_DATA, PR_SET_MM_END_DATA – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM_START_DATA, PR_SET_MM_END_DATA – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_START_DATA, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_END_DATA, unsigned long addr, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>PR_SET_MM_START_DATA</b></dt> 
<dd>Set the address above which initialized and uninitialized (bss) data are placed. The corresponding memory area must be readable and writable, but not executable or shareable.</dd> 
<dt><b>PR_SET_MM_END_DATA</b></dt> 
<dd>Set the address below which initialized and uninitialized (bss) data are placed. The corresponding memory area must be readable and writable, but not executable or shareable.</dd>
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
