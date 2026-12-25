---
title: "PR_GET_FPEMU(2)"
name: "pr_get_fpemu"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_fpemu/"
description: "pr_get_fpemu – get the floating-point emulation control bits"
---

<p>PR_GET_FPEMU – get the floating-point emulation control bits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_FPEMU, int *fpemu);</code></pre><h2>DESCRIPTION</h2>
<p>Return floating-point emulation control bits, in the location pointed to by <i>fpemu</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>fpemu</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. ia64 only.</p> <h2>HISTORY</h2>
<p>Linux 2.4.18, 2.5.9. (ia64)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_fpemu/">PR_SET_FPEMU</a></b>(2const)</p>
