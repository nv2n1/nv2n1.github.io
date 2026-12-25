---
title: "PR_CAP_AMBIENT_RAISE(2)"
name: "pr_cap_ambient_raise"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_cap_ambient_raise/"
description: "pr_cap_ambient_raise – add to the ambient capability set of the calling thread"
---

<p>PR_CAP_AMBIENT_RAISE – add to the ambient capability set of the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_RAISE, long cap, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>The capability specified in <i>cap</i> is added to the ambient capability set. The specified capability must already be present in both the permitted and the inheritable sets of the process. This operation is not permitted if the <b>SECBIT_NO_CAP_AMBIENT_RAISE</b> securebit is set.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>cap</i> does not specify a valid capability.</dd> 
<dt><b>EPERM</b></dt> 
<dd>either the capability specified in <i>cap</i> is not present in the process's permitted and inheritable capability sets, or the <b>PR_CAP_AMBIENT_LOWER</b> securebit has been set.</dd>
</dl> <h2>VERSIONS</h2>
<p>See <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const), <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3)</p>
