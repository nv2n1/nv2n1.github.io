---
title: "PR_GET_DUMPABLE(2)"
name: "pr_get_dumpable"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_dumpable/"
description: "pr_get_dumpable – get the \"dumpable\" attribute of the calling process"
---

<p>PR_GET_DUMPABLE – get the &quot;dumpable&quot; attribute of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_DUMPABLE);</code></pre><h2>DESCRIPTION</h2>
<p>Return the current state of the calling process's &quot;dumpable&quot; attribute. See <b><a href="/docs/linux/man/2-pr_set_dumpable/">PR_SET_DUMPABLE</a></b>(2const).</p> <h2>RETURN VALUE</h2>
<p>On success, return the value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.3.20.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_dumpable/">PR_SET_DUMPABLE</a></b>(2const)</p>
