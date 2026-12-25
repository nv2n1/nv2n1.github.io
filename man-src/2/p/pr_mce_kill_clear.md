---
title: "PR_MCE_KILL_CLEAR(2)"
name: "pr_mce_kill_clear"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_mce_kill_clear/"
description: "pr_mce_kill_clear – clear the machine check memory corruption kill policy"
---

<p>PR_MCE_KILL_CLEAR – clear the machine check memory corruption kill policy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_MCE_KILL, PR_MCE_KILL_CLEAR, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Clear the thread memory corruption kill policy and use the system-wide default.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>FILES</h2>
<dl> 
<dt><i>/proc/sys/vm/memory_failure_early_kill</i></dt> 
<dd>This file defines the system-wide default.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.32.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_mce_kill/">PR_MCE_KILL</a></b>(2const), <b><a href="/docs/linux/man/5-proc_sys_vm/">proc_sys_vm</a></b>(5)</p>
