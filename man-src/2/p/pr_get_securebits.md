---
title: "PR_GET_SECUREBITS(2)"
name: "pr_get_securebits"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_securebits/"
description: "pr_get_securebits – get the \"securebits\" flags of the calling thread"
---

<p>PR_GET_SECUREBITS – get the &quot;securebits&quot; flags of the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_SECUREBITS);</code></pre><h2>DESCRIPTION</h2>
<p>Return the &quot;securebits&quot; flags of the calling thread. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_GET_SECUREBITS</b>, returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.26.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_securebits/">PR_SET_SECUREBITS</a></b>(2const), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
