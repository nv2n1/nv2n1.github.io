---
title: "PR_GET_TIMING(2)"
name: "pr_get_timing"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_timing/"
description: "pr_get_timing – get the process timing mode"
---

<p>PR_GET_TIMING – get the process timing mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_TIMING);</code></pre><h2>DESCRIPTION</h2>
<p>Return which process timing method is currently in use.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_GET_TIMING</b> returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_timing/">PR_SET_TIMING</a></b>(2const)</p>
