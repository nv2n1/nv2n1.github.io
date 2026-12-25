---
title: "PR_MCE_KILL(2)"
name: "pr_mce_kill"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_mce_kill/"
description: "pr_mce_kill – set the machine check memory corruption kill policy"
---

<p>PR_MCE_KILL – set the machine check memory corruption kill policy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_MCE_KILL, long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Set the machine check memory corruption kill policy for the calling thread.</p>
<p><i>op</i> is one of the following operations:</p>
<dl> 
<dt><b>PR_MCE_KILL_CLEAR</b></dt> 
 
<dt><b>PR_MCE_KILL_SET</b></dt> 

</dl>
<p>The policy is inherited by children.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.32.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_mce_kill_clear/">PR_MCE_KILL_CLEAR</a></b>(2const), <b><a href="/docs/linux/man/2-pr_mce_kill_set/">PR_MCE_KILL_SET</a></b>(2const), <b><a href="/docs/linux/man/2-pr_mce_kill_get/">PR_MCE_KILL_GET</a></b>(2const)</p>
