---
title: "PR_GET_MDWE(2)"
name: "pr_get_mdwe"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_mdwe/"
description: "pr_get_mdwe – get the Memory-Deny-Write-Execute protection mask for the calling process"
---

<p>PR_GET_MDWE – get the Memory-Deny-Write-Execute protection mask for the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_MDWE, 0L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Return the Memory-Deny-Write-Execute protection mask of the calling process. See <b><a href="/docs/linux/man/2-pr_set_mdwe/">PR_SET_MDWE</a></b>(2const) for information on the protection mask bits.</p> <h2>RETURN VALUE</h2>
<p>On success, a nonnegative value is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_mdwe/">PR_SET_MDWE</a></b>(2const)</p>
