---
title: "PR_SVE_GET_VL(2)"
name: "pr_sve_get_vl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_sve_get_vl/"
description: "pr_sve_get_vl – get the thread's SVE vector length"
---

<p>PR_SVE_GET_VL – get the thread's SVE vector length</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SVE_GET_VL);</code></pre><h2>DESCRIPTION</h2>
<p>Get the thread's current SVE vector length configuration.</p>
<p>This operation returns a nonnegative value that describes the <i>current</i> configuration. The bits corresponding to <b>PR_SVE_VL_LEN_MASK</b> contain the currently configured vector length in bytes. The bit corresponding to <b>PR_SVE_VL_INHERIT</b> indicates whether the vector length will be inherited across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_SVE_GET_VL</b>, return the nonnegative values described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>SVE is not available on this platform.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. arm64 only.</p> <h2>HISTORY</h2>
<p>Linux 4.15 (arm64).</p> <h2>CAVEATS</h2>
<p>There is no way to determine whether there is a pending vector length change that has not yet taken effect.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_sve_set_vl/">PR_SVE_SET_VL</a></b>(2const)</p>
<p>For more information, see the kernel source file <i>Documentation/arch/arm64/sve.rst</i>.</p>
