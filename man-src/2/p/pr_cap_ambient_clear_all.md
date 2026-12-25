---
title: "PR_CAP_AMBIENT_CLEAR_ALL(2)"
name: "pr_cap_ambient_clear_all"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_cap_ambient_clear_all/"
description: "pr_cap_ambient_clear_all – clear the ambient capability set of the calling thread"
---

<p>PR_CAP_AMBIENT_CLEAR_ALL – clear the ambient capability set of the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_CLEAR_ALL, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>All capabilities will be removed from the ambient capability set.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>See <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const), <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3)</p>
