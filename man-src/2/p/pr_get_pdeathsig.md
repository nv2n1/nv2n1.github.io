---
title: "PR_GET_PDEATHSIG(2)"
name: "pr_get_pdeathsig"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_pdeathsig/"
description: "pr_get_pdeathsig – get the parent-death signal number of the calling process"
---

<p>PR_GET_PDEATHSIG – get the parent-death signal number of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_PDEATHSIG, int *sig);</code></pre><h2>DESCRIPTION</h2>
<p>Return the parent-death signal number of the calling process, in the location pointed to by <i>sig</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>sig</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.3.15.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_pdeathsig/">PR_SET_PDEATHSIG</a></b>(2const)</p>
