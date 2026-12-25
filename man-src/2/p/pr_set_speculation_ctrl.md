---
title: "PR_SET_SPECULATION_CTRL(2)"
name: "pr_set_speculation_ctrl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_speculation_ctrl/"
description: "pr_set_speculation_ctrl – set the state of a speculation misfeature for the calling thread"
---

<p>PR_SET_SPECULATION_CTRL – set the state of a speculation misfeature for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_SPECULATION_CTRL, long misfeature, long val, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the state of the speculation misfeature specified in <i>misfeature</i>. The speculation-misfeature settings are per-thread attributes.</p>
<p>Currently, <i>misfeature</i> must be one of:</p>
<dl> 
<dt><b>PR_SPEC_STORE_BYPASS</b></dt> 
<dd>Set the state of the speculative store bypass misfeature.</dd> 
<dt><b>PR_SPEC_INDIRECT_BRANCH</b> (since Linux 4.20)</dt> 
<dd>Set the state of the indirect branch speculation misfeature.</dd>
</dl>
<p>The <i>val</i> argument is used to hand in the control value, which is one of the following:</p>
<dl> 
<dt><b>PR_SPEC_ENABLE</b></dt> 
<dd>The speculation feature is enabled, mitigation is disabled.</dd> 
<dt><b>PR_SPEC_DISABLE</b></dt> 
<dd>The speculation feature is disabled, mitigation is enabled.</dd> 
<dt><b>PR_SPEC_FORCE_DISABLE</b></dt> 
<dd>Same as <b>PR_SPEC_DISABLE</b>, but cannot be undone.</dd> 
<dt><b>PR_SPEC_DISABLE_NOEXEC</b> (since Linux 5.1)</dt> 
<dd>Same as <b>PR_SPEC_DISABLE</b>, but the state will be cleared on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). Currently only supported for <b>PR_SPEC_STORE_BYPASS</b>.</dd>
</dl>
<p>The speculation feature can also be controlled by the <b>spec_store_bypass_disable</b> boot parameter. This parameter may enforce a read-only policy which will result in the <b>prctl</b>() call failing with the error <b>ENXIO</b>. For further details, see the kernel source file <i>Documentation/admin-guide/kernel-parameters.rst</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENODEV</b></dt> 
<dd>The kernel or CPU does not support the requested speculation <i>misfeature</i>.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>The control of the selected speculation misfeature is not possible. See <b>PR_GET_SPECULATION_CTRL</b> for the bit fields to determine which option is available.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The speculation was disabled with <b>PR_SPEC_FORCE_DISABLE</b> and caller tried to enable it again.</dd> 
<dt><b>ERANGE</b></dt> 
<dd><i>misfeature</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_speculation_ctrl/">PR_GET_SPECULATION_CTRL</a></b>(2const)</p>
