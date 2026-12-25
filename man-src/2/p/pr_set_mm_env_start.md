---
title: "PR_SET_MM_ENV_START(2)"
name: "pr_set_mm_env_start"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_env_start/"
description: "PR_SET_MM_ARG_START, PR_SET_MM_ARG_END, PR_SET_MM_ENV_START, PR_SET_MM_ENV_END – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM_ARG_START, PR_SET_MM_ARG_END, PR_SET_MM_ENV_START, PR_SET_MM_ENV_END – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_ARG_START, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_ARG_END, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_ENV_START, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_ENV_END, unsigned long addr, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>PR_SET_MM_ARG_START</b></dt> 
<dd>Set the address above which the program command line is placed.</dd> 
<dt><b>PR_SET_MM_ARG_END</b></dt> 
<dd>Set the address below which the program command line is placed.</dd> 
<dt><b>PR_SET_MM_ENV_START</b></dt> 
<dd>Set the address above which the program environment is placed.</dd> 
<dt><b>PR_SET_MM_ENV_END</b></dt> 
<dd>Set the address below which the program environment is placed.</dd>
</dl>
<p>The address passed with these calls should belong to a process stack area. Thus, the corresponding memory area must be readable, writable, and (depending on the kernel configuration) have the <b>MAP_GROWSDOWN</b> attribute set (see <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is greater than <b>TASK_SIZE</b> (the limit on the size of the user address space for this architecture).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const)</p>
