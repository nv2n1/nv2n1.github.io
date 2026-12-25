---
title: "PR_GET_UNALIGN(2)"
name: "pr_get_unalign"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_unalign/"
description: "pr_get_unalign – get unaligned access control bits"
---

<p>PR_GET_UNALIGN – get unaligned access control bits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_UNALIGN, unsigned int *bits);</code></pre><h2>DESCRIPTION</h2>
<p>Return unaligned access control bits, in the location pointed to by <i>bits</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>bits</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>See <b><a href="/docs/linux/man/2-pr_set_unalign/">PR_SET_UNALIGN</a></b>(2const).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_unalign/">PR_SET_UNALIGN</a></b>(2const)</p>
