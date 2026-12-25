---
title: "PR_SET_NO_NEW_PRIVS(2)"
name: "pr_set_no_new_privs"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_no_new_privs/"
description: "pr_set_no_new_privs – set the calling thread's no_new_privs attribute"
---

<p>PR_SET_NO_NEW_PRIVS – set the calling thread's no_new_privs attribute</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_NO_NEW_PRIVS, 1L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Set the calling thread's <i>no_new_privs</i> attribute. With <i>no_new_privs</i> set to 1, <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) promises not to grant privileges to do anything that could not have been done without the <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call (for example, rendering the set-user-ID and set-group-ID mode bits, and file capabilities non-functional).</p>
<p>Once set, the <i>no_new_privs</i> attribute cannot be unset. The setting of this attribute is inherited by children created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), and preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The second argument is not equal to <i>1L</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/status</i></dt> 
<dd>Since Linux 4.10, the value of a thread's <i>no_new_privs</i> attribute can be viewed via the <i>NoNewPrivs</i> field in this file.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_no_new_privs/">PR_GET_NO_NEW_PRIVS</a></b>(2const), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)</p>
<p>For more information, see the kernel source file <i>Documentation/userspace-api/no_new_privs.rst</i>.</p>
