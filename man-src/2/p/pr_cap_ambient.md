---
title: "PR_CAP_AMBIENT(2)"
name: "pr_cap_ambient"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_cap_ambient/"
description: "pr_cap_ambient – read or change the ambient capability set of the calling thread"
---

<p>PR_CAP_AMBIENT – read or change the ambient capability set of the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_CAP_AMBIENT, long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Reads or changes the ambient capability set of the calling thread, according to the value of <i>op</i>, which must be one of the following:</p>
<dl> 
<dt><b>PR_CAP_AMBIENT_RAISE</b></dt> 
 
<dt><b>PR_CAP_AMBIENT_LOWER</b></dt> 
 
<dt><b>PR_CAP_AMBIENT_IS_SET</b></dt> 
 
<dt><b>PR_CAP_AMBIENT_CLEAR_ALL</b></dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, a nonnegative value is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is not a valid value.</dd>
</dl> <h2>VERSIONS</h2>
<p>Higher-level interfaces layered on top of the above operations are provided in the <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3) library in the form of <b>cap_get_ambient</b>(3), <b>cap_set_ambient</b>(3), and <b>cap_reset_ambient</b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_cap_ambient_raise/">PR_CAP_AMBIENT_RAISE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_cap_ambient_lower/">PR_CAP_AMBIENT_LOWER</a></b>(2const), <b><a href="/docs/linux/man/2-pr_cap_ambient_is_set/">PR_CAP_AMBIENT_IS_SET</a></b>(2const), <b><a href="/docs/linux/man/2-pr_cap_ambient_clear_all/">PR_CAP_AMBIENT_CLEAR_ALL</a></b>(2const), <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3), <b>cap_get_ambient</b>(3), <b>cap_set_ambient</b>(3), <b>cap_reset_ambient</b>(3)</p>
