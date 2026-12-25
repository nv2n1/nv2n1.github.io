---
title: "PR_CAP_AMBIENT_IS_SET(2)"
name: "pr_cap_ambient_is_set"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_cap_ambient_is_set/"
description: "pr_cap_ambient_is_set – read the ambient capability set of the calling thread"
---

<p>PR_CAP_AMBIENT_IS_SET – read the ambient capability set of the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_IS_SET, long cap, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>This call returns 1 if the capability in <i>cap</i> is in the ambient capability set and 0 if it is not.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the boolean value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>cap</i> does not specify a valid capability.</dd>
</dl> <h2>VERSIONS</h2>
<p>See <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const), <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3)</p>
