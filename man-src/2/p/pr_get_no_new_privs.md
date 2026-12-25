---
title: "PR_GET_NO_NEW_PRIVS(2)"
name: "pr_get_no_new_privs"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_no_new_privs/"
description: "pr_get_no_new_privs – get the calling thread's no_new_privs attribute"
---

<p>PR_GET_NO_NEW_PRIVS – get the calling thread's no_new_privs attribute</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_NO_NEW_PRIVS, 0L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Return the value of the <i>no_new_privs</i> attribute for the calling thread. A value of 0 indicates the regular <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) behavior. A value of 1 indicates <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) will operate in the privilege-restricting mode described in <b><a href="/docs/linux/man/2-pr_set_no_new_privs/">PR_SET_NO_NEW_PRIVS</a></b>(2const).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_GET_NO_NEW_PRIVS</b> returns the boolean value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>FILES</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/status</i></dt> 
<dd>Since Linux 4.10, the value of a thread's <i>no_new_privs</i> attribute can be viewed via the <i>NoNewPrivs</i> field in this file.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_no_new_privs/">PR_SET_NO_NEW_PRIVS</a></b>(2const)</p>
