---
title: "PR_SET_TIMING(2)"
name: "pr_set_timing"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_timing/"
description: "pr_set_timing – set the process timing mode"
---

<p>PR_SET_TIMING – set the process timing mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_TIMING, long mode);</code></pre><h2>DESCRIPTION</h2>
<p>Set whether to use (normal, traditional) statistical process timing or accurate timestamp-based process timing, by passing <b>PR_TIMING_STATISTICAL</b> or <b>PR_TIMING_TIMESTAMP</b> to <i>mode</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is not <b>PR_TIMING_STATISTICAL</b>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.0.</p> <h2>CAVEATS</h2>
<p><b>PR_TIMING_TIMESTAMP</b> is not currently implemented (attempting to set this mode will yield the error <b>EINVAL</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_timing/">PR_GET_TIMING</a></b>(2const)</p>
