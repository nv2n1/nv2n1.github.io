---
title: "PR_GET_NAME(2)"
name: "pr_get_name"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_name/"
description: "PR_SET_NAME, PR_GET_NAME – operations on a process or thread"
---

<p>PR_SET_NAME, PR_GET_NAME – operations on a process or thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_NAME, const char *name);
int prctl(PR_GET_NAME, char name[16]);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>PR_SET_NAME</b></dt> 
<dd>Set the name of the calling thread, using the value in the location pointed to by <i>name</i>.</dd>
<dd>The name can be up to 16 bytes long, including the terminating null byte. If the length of the string, including the terminating null byte, exceeds 16 bytes, the string is silently truncated.</dd></dl>
<dl> 
<dt><b>PR_GET_NAME</b> (since Linux 2.6.11)</dt> 
<dd>Return the name of the calling thread, in the buffer pointed to by <i>name</i>. The returned string will be null-terminated.</dd>
</dl>
<p>This is the same attribute that can be set via <b><a href="/docs/linux/man/3-pthread_setname_np/">pthread_setname_np</a></b>(3) and retrieved using <b><a href="/docs/linux/man/3-pthread_getname_np/">pthread_getname_np</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>name</i> is an invalid address.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/self/task/</i>tid<i>/comm</i></dt> 
<dd>The attribute is likewise accessible via this file (see <b><a href="/docs/linux/man/5-proc_pid_comm/">proc_pid_comm</a></b>(5)), where <i>tid</i> is the thread ID of the calling thread, as returned by <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>PR_SET_NAME</b></dt> 
<dd>Linux 2.6.9.</dd> 
<dt><b>PR_GET_NAME</b></dt> 
<dd>Linux 2.6.11.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/3-pthread_setname_np/">pthread_setname_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_getname_np/">pthread_getname_np</a></b>(3), <b><a href="/docs/linux/man/5-proc_pid_comm/">proc_pid_comm</a></b>(5)</p>
