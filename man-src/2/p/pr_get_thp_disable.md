---
title: "PR_GET_THP_DISABLE(2)"
name: "pr_get_thp_disable"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_thp_disable/"
description: "pr_get_thp_disable – get the state of the \"THP disable\" flags for the calling thread"
---

<p>PR_GET_THP_DISABLE – get the state of the &quot;THP disable&quot; flags for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_THP_DISABLE, 0L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Return a value whose bits indicate how THP-disable is configured for the calling thread. The returned value is interpreted as follows:</p>
<dl> 
<dt><b>0b00</b></dt> 
<dd>No THP-disable behavior specified.</dd> 
<dt><b>0b01</b></dt> 
<dd>THP is entirely disabled for this process.</dd> 
<dt><b>0b11</b></dt> 
<dd>THP-except-advised mode is set for this process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_GET_THP_DISABLE</b>, returns the value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.15.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_thp_disable/">PR_SET_THP_DISABLE</a></b>(2const)</p>
