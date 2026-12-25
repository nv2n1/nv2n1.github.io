---
title: "PR_CAPBSET_DROP(2)"
name: "pr_capbset_drop"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_capbset_drop/"
description: "pr_capbset_drop – drop a capability from the calling thread's capability bounding set"
---

<p>PR_CAPBSET_DROP – drop a capability from the calling thread's capability bounding set</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_CAPBSET_DROP, long cap);</code></pre><h2>DESCRIPTION</h2>
<p>Drop the capability specified by <i>cap</i> from the calling thread's capability bounding set. Any children of the calling thread will inherit the newly reduced bounding set.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>File capabilities are not enabled in the kernel.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>cap</i> does not specify a valid capability.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_SETPCAP</b> capability.</dd>
</dl> <h2>VERSIONS</h2>
<p>A higher-level interface layered on top of this operation is provided in the <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3) library in the form of <b><a href="/docs/linux/man/3-cap_drop_bound/">cap_drop_bound</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.25.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_capbset_read/">PR_CAPBSET_READ</a></b>(2const), <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3), <b><a href="/docs/linux/man/3-cap_drop_bound/">cap_drop_bound</a></b>(3)</p>
