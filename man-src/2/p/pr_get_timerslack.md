---
title: "PR_GET_TIMERSLACK(2)"
name: "pr_get_timerslack"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_timerslack/"
description: "pr_get_timerslack – get the \"current\" timer slack value for the calling thread"
---

<p>PR_GET_TIMERSLACK – get the &quot;current&quot; timer slack value for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_TIMERSLACK);</code></pre><h2>DESCRIPTION</h2>
<p>Return the &quot;current&quot; timer slack value of the calling thread.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>FILES</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/timerslack_ns</i></dt> 

</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.28.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_timerslack/">PR_SET_TIMERSLACK</a></b>(2const), <b><a href="/docs/linux/man/5-proc_pid_timerslack_ns/">proc_pid_timerslack_ns</a></b>(5)</p>
