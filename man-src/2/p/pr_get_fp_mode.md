---
title: "PR_GET_FP_MODE(2)"
name: "pr_get_fp_mode"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_fp_mode/"
description: "pr_get_fp_mode – get the floating point mode of the calling process"
---

<p>PR_GET_FP_MODE – get the floating point mode of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_FP_MODE);</code></pre><h2>DESCRIPTION</h2>
<p>Return a bit mask which represents the current floating-point mode (see <b><a href="/docs/linux/man/2-pr_set_fp_mode/">PR_SET_FP_MODE</a></b>(2const) for details).</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux. MIPS only.</p> <h2>HISTORY</h2>
<p>Linux 4.0 (MIPS).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_fp_mode/">PR_GET_FP_MODE</a></b>(2const)</p>
