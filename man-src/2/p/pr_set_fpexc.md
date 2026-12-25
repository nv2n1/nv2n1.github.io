---
title: "PR_SET_FPEXC(2)"
name: "pr_set_fpexc"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_fpexc/"
description: "pr_set_fpexc – set the floating-point exception mode"
---

<p>PR_SET_FPEXC – set the floating-point exception mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_FPEXC, unsigned long mode);</code></pre><h2>DESCRIPTION</h2>
<p>Set floating-point exception mode to <i>mode</i>, which can be one of the following values.</p>
<dl> 
<dt><b>PR_FP_EXC_SW_ENABLE</b></dt> 
<dd>Use FPEXC for FP exception enables.</dd> 
<dt><b>PR_FP_EXC_DIV</b></dt> 
<dd>Use FPEXC for floating-point divide by zero.</dd> 
<dt><b>PR_FP_EXC_OVF</b></dt> 
<dd>Use FPEXC for floating-point overflow.</dd> 
<dt><b>PR_FP_EXC_UND</b></dt> 
<dd>Use FPEXC for floating-point underflow.</dd> 
<dt><b>PR_FP_EXC_RES</b></dt> 
<dd>Use FPEXC for floating-point inexact result.</dd> 
<dt><b>PR_FP_EXC_INV</b></dt> 
<dd>Use FPEXC for floating-point invalid operation.</dd> 
<dt><b>PR_FP_EXC_DISABLED</b></dt> 
<dd>Use FPEXC for FP exceptions disabled.</dd> 
<dt><b>PR_FP_EXC_NONRECOV</b></dt> 
<dd>Use FPEXC for async nonrecoverable exception mode.</dd> 
<dt><b>PR_FP_EXC_ASYNC</b></dt> 
<dd>Use FPEXC for async recoverable exception mode.</dd> 
<dt><b>PR_FP_EXC_PRECISE</b></dt> 
<dd>Use FPEXC for precise exception mode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. PowerPC only.</p> <h2>HISTORY</h2>
<p>Linux 2.4.21, 2.5.32. (PowerPC)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_fpexc/">PR_GET_FPEXC</a></b>(2const)</p>
