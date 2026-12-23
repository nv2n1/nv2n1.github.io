---
title: "PR_GET_SECCOMP(2)"
name: "pr_get_seccomp"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_seccomp/"
description: "pr_get_seccomp – get the secure computing mode"
---

<p>PR_GET_SECCOMP – get the secure computing mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_SECCOMP);</code></pre><h2>DESCRIPTION</h2>
<p>Return the secure computing mode of the calling thread.</p>
<p>If the caller is not in secure computing mode, this operation returns 0; if the caller is in strict secure computing mode, then the <b>prctl</b>() call will cause a <b>SIGKILL</b> signal to be sent to the process. If the caller is in filter mode, and this system call is allowed by the seccomp filters, it returns 2; otherwise, the process is killed with a <b>SIGKILL</b> signal.</p>
<p>This operation is available only if the kernel is configured with <b>CONFIG_SECCOMP</b> enabled.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error; or the process is killed.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel was not configured with <b>CONFIG_SECCOMP</b>.</dd> 
<dt><b>SIGKILL</b></dt> 
<dd>The caller is in strict secure computing mode.</dd> 
<dt><b>SIGKILL</b></dt> 
<dd>The caller is in filter mode, and this system call is not allowed by the seccomp filters.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/status</i></dt> 
<dd>Since Linux 3.8, the <i>Seccomp</i> field of this file provides a method of obtaining the same information, without the risk that the process is killed; see <b>proc_pid_status</b>(5).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.23.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_seccomp/">PR_SET_SECCOMP</a></b>(2const), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)</p>
