---
title: "PR_MCE_KILL_SET(2)"
name: "pr_mce_kill_set"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_mce_kill_set/"
description: "pr_mce_kill_set – set the machine check memory corruption kill policy"
---

<p>PR_MCE_KILL_SET – set the machine check memory corruption kill policy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_MCE_KILL, PR_MCE_KILL_SET, long pol, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Use a thread-specific memory corruption kill policy.</p>
<p><i>pol</i> defines whether the policy is <i>early kill</i> (<b>PR_MCE_KILL_EARLY</b>), <i>late kill</i> (<b>PR_MCE_KILL_LATE</b>), or the system-wide default (<b>PR_MCE_KILL_DEFAULT</b>).</p>
<p>Early kill means that the thread receives a <b>SIGBUS</b> signal as soon as hardware memory corruption is detected inside its address space.</p>
<p>In late kill mode, the process is killed only when it accesses a corrupted page. See <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) for more information on the <b>SIGBUS</b> signal.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>pol</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.32.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_mce_kill/">PR_MCE_KILL</a></b>(2const)</p>
