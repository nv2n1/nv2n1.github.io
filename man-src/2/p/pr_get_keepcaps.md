---
title: "PR_GET_KEEPCAPS(2)"
name: "pr_get_keepcaps"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_keepcaps/"
description: "pr_get_keepcaps – get the state of the \"keep capabilities\" flag"
---

<p>PR_GET_KEEPCAPS – get the state of the &quot;keep capabilities&quot; flag</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_KEEPCAPS);</code></pre><h2>DESCRIPTION</h2>
<p>Return the current state of the calling thread's &quot;keep capabilities&quot; flag. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) for a description of this flag.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the boolean value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.18.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_keepcaps/">PR_SET_KEEPCAPS</a></b>(2const)</p>
