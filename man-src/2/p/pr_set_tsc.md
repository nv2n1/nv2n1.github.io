---
title: "PR_SET_TSC(2)"
name: "pr_set_tsc"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_tsc/"
description: "pr_set_tsc – change whether the timestamp counter can be read by the process"
---

<p>PR_SET_TSC – change whether the timestamp counter can be read by the process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_TSC, long flag);</code></pre><h2>DESCRIPTION</h2>
<p>Set the state of the flag determining whether the timestamp counter can be read by the process. Pass <b>PR_TSC_ENABLE</b> to <i>flag</i> to allow it to be read, or <b>PR_TSC_SIGSEGV</b> to generate a <b>SIGSEGV</b> when the process tries to read the timestamp counter.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>flag</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. x86 only.</p> <h2>HISTORY</h2>
<p>Linux 2.6.26 (x86).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_tsc/">PR_GET_TSC</a></b>(2const)</p>
