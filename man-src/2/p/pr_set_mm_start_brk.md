---
title: "PR_SET_MM_START_BRK(2)"
name: "pr_set_mm_start_brk"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_start_brk/"
description: "pr_set_mm_start_brk – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM_START_BRK – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_START_BRK, unsigned long addr, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Set the address above which the program heap can be expanded with <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2) call.</p>
<p>The address must be greater than the ending address of the current program data segment. In addition, the combined size of the resulting heap and the data segment can't exceed the <b>RLIMIT_DATA</b> resource limit (see <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is greater than <b>TASK_SIZE</b> (the limit on the size of the user address space for this architecture).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is less than or equal to the end of the data segment or specifies a value that would cause the <b>RLIMIT_DATA</b> resource limit to be exceeded.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const)</p>
