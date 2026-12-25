---
title: "PR_GET_TSC(2)"
name: "pr_get_tsc"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_tsc/"
description: "pr_get_tsc – get wether the timestamp counter can be read"
---

<p>PR_GET_TSC – get wether the timestamp counter can be read</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_TSC, int *flag);</code></pre><h2>DESCRIPTION</h2>
<p>Return the state of the flag determining whether the timestamp counter can be read, in the location pointed to by <i>flag</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>flag</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. x86 only.</p> <h2>HISTORY</h2>
<p>Linux 2.6.26 (x86).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_tsc/">PR_SET_TSC</a></b>(2const)</p>
