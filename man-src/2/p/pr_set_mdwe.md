---
title: "PR_SET_MDWE(2)"
name: "pr_set_mdwe"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mdwe/"
description: "pr_set_mdwe – set the Memory-Deny-Write-Execute protection mask for the calling process"
---

<p>PR_SET_MDWE – set the Memory-Deny-Write-Execute protection mask for the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MDWE, unsigned long mask, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Set the calling process' Memory-Deny-Write-Execute protection mask. Once protection bits are set, they can not be changed.</p>
<p><i>mask</i> must be a bit mask of:</p>
<dl> 
<dt><b>PR_MDWE_REFUSE_EXEC_GAIN</b></dt> 
<dd>New memory mappings can't be writable and executable. Non-executable mappings can't become executable.</dd> 
<dt><b>PR_MDWE_NO_INHERIT (since Linux 6.6)</b></dt> 
<dd>Do not propagate MDWE protection to child processes on <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). Setting this bit requires setting <b>PR_MDWE_REFUSE_EXEC_GAIN</b> too.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>mask</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_mdwe/">PR_GET_MDWE</a></b>(2const)</p>
