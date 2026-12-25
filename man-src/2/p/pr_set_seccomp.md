---
title: "PR_SET_SECCOMP(2)"
name: "pr_set_seccomp"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_seccomp/"
description: "pr_set_seccomp – set the secure computing mode"
---

<p>PR_SET_SECCOMP – set the secure computing mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
[[deprecated]]
int prctl(PR_SET_SECCOMP, long mode, ...);
[[deprecated]]
int prctl(PR_SET_SECCOMP, SECCOMP_MODE_STRICT);
[[deprecated]]
int prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER,
          struct sock_fprog *filter);</code></pre><h2>DESCRIPTION</h2>
<p>Set the secure computing (seccomp) mode for the calling thread, to limit the available system calls. The more recent <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) system call provides a superset of the functionality of <b>PR_SET_SECCOMP</b>, and is the preferred interface for new applications.</p>
<p>The seccomp mode is selected via <i>mode</i>. The seccomp constants are defined in <i>&lt;linux/seccomp.h&gt;</i>. The following values can be specified:</p>
<dl> 
<dt><b>SECCOMP_MODE_STRICT</b> (since Linux 2.6.23)</dt> 
<dd>See the description of <b>SECCOMP_SET_MODE_STRICT</b> in <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2).</dd>
<dd>This operation is available only if the kernel is configured with <b>CONFIG_SECCOMP</b> enabled.</dd></dl>
<dl> 
<dt><b>SECCOMP_MODE_FILTER</b> (since Linux 3.5)</dt> 
<dd>The allowed system calls are defined by a pointer to a Berkeley Packet Filter passed in <i>filter</i>. It can be designed to filter arbitrary system calls and system call arguments. See the description of <b>SECCOMP_SET_MODE_FILTER</b> in <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2).</dd>
<dd>This operation is available only if the kernel is configured with <b>CONFIG_SECCOMP_FILTER</b> enabled.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd><i>mode</i> is <b>SECCOMP_MODE_FILTER</b>, but the process does not have the <b>CAP_SYS_ADMIN</b> capability or has not set the <i>no_new_privs</i> attribute (see <b><a href="/docs/linux/man/2-pr_set_no_new_privs/">PR_SET_NO_NEW_PRIVS</a></b>(2const)).</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>mode</i> is <b>SECCOMP_MODE_FILTER</b>, and <i>filter</i> is an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is not a valid value.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel was not configured with <b>CONFIG_SECCOMP</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is <b>SECCOMP_MODE_FILTER</b>, and the kernel was not configured with <b>CONFIG_SECCOMP_FILTER</b>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.23.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_seccomp/">PR_GET_SECCOMP</a></b>(2const), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)</p>
