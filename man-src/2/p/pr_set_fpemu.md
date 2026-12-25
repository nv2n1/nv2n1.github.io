---
title: "PR_SET_FPEMU(2)"
name: "pr_set_fpemu"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_fpemu/"
description: "pr_set_fpemu – set floating-point emulation control bits"
---

<p>PR_SET_FPEMU – set floating-point emulation control bits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_FPEMU, long fpemu);</code></pre><h2>DESCRIPTION</h2>
<p>Set floating-point emulation control bits to <i>fpemu</i>. Pass <b>PR_FPEMU_NOPRINT</b> to silently emulate floating-point operation accesses, or <b>PR_FPEMU_SIGFPE</b> to not emulate floating-point operations and send <b>SIGFPE</b> instead.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>fpemu</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. ia64 only.</p> <h2>HISTORY</h2>
<p>Linux 2.4.18, 2.5.9. (ia64)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_fpemu/">PR_GET_FPEMU</a></b>(2const)</p>
