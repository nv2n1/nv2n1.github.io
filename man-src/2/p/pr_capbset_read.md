---
title: "PR_CAPBSET_READ(2)"
name: "pr_capbset_read"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_capbset_read/"
description: "pr_capbset_read – read the calling thread's capability bounding set"
---

<p>PR_CAPBSET_READ – read the calling thread's capability bounding set</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_CAPBSET_READ, long cap);</code></pre><h2>DESCRIPTION</h2>
<p>Return 1 if the capability specified in <i>cap</i> is in the calling thread's capability bounding set, or 0 if it is not.</p>
<p>The capability constants are defined in <i>&lt;linux/capability.h&gt;</i>.</p>
<p>The capability bounding set dictates whether the process can receive the capability through a file's permitted capability set on a subsequent call to <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the boolean value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>cap</i> does not specify a valid capability.</dd>
</dl> <h2>VERSIONS</h2>
<p>A higher-level interface layered on top of this operation is provided in the <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3) library in the form of <b><a href="/docs/linux/man/3-cap_get_bound/">cap_get_bound</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.25.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_capbset_drop/">PR_CAPBSET_DROP</a></b>(2const), <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_bound/">cap_get_bound</a></b>(3)</p>
