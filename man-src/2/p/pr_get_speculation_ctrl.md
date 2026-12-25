---
title: "PR_GET_SPECULATION_CTRL(2)"
name: "pr_get_speculation_ctrl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_speculation_ctrl/"
description: "pr_get_speculation_ctrl – get the state of a speculation misfeature for the calling thread"
---

<p>PR_GET_SPECULATION_CTRL – get the state of a speculation misfeature for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_SPECULATION_CTRL, long misfeature, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Return the state of the speculation misfeature specified in <i>misfeature</i>.</p>
<p>Currently, <i>misfeature</i> must be one of:</p>
<dl> 
<dt><b>PR_SPEC_STORE_BYPASS</b></dt> 
<dd>Get the state of the speculative store bypass misfeature.</dd> 
<dt><b>PR_SPEC_INDIRECT_BRANCH</b> (since Linux 4.20)</dt> 
<dd>Get the state of the indirect branch speculation misfeature.</dd>
</dl>
<p>The return value uses bits 0-4 with the following meaning:</p>
<dl> 
<dt><b>PR_SPEC_PRCTL</b></dt> 
<dd>Mitigation can be controlled per thread by <b><a href="/docs/linux/man/2-pr_set_speculation_ctrl/">PR_SET_SPECULATION_CTRL</a></b>(2const).</dd> 
<dt><b>PR_SPEC_ENABLE</b></dt> 
<dd>The speculation feature is enabled, mitigation is disabled.</dd> 
<dt><b>PR_SPEC_DISABLE</b></dt> 
<dd>The speculation feature is disabled, mitigation is enabled.</dd> 
<dt><b>PR_SPEC_FORCE_DISABLE</b></dt> 
<dd>Same as <b>PR_SPEC_DISABLE</b> but cannot be undone.</dd> 
<dt><b>PR_SPEC_DISABLE_NOEXEC</b> (since Linux 5.1)</dt> 
<dd>Same as <b>PR_SPEC_DISABLE</b>, but the state will be cleared on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd>
</dl>
<p>If all bits are 0, then the CPU is not affected by the speculation misfeature.</p>
<p>If <b>PR_SPEC_PRCTL</b> is set, then per-thread control of the mitigation is available. If not set, <b><a href="/docs/linux/man/2-pr_set_speculation_ctrl/">PR_SET_SPECULATION_CTRL</a></b>(2const) for the speculation misfeature will fail.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_GET_SPECULATION_CTRL</b> returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENODEV</b></dt> 
<dd>The kernel or CPU does not support the requested speculation <i>misfeature</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_speculation_ctrl/">PR_SET_SPECULATION_CTRL</a></b>(2const)</p>
