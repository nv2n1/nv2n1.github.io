---
title: "PR_GET_TID_ADDRESS(2)"
name: "pr_get_tid_address"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_tid_address/"
description: "pr_get_tid_address – get the clear_child_tid address"
---

<p>PR_GET_TID_ADDRESS – get the clear_child_tid address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_TID_ADDRESS, int **addrp);</code></pre><h2>DESCRIPTION</h2>
<p>Return the <i>clear_child_tid</i> address set by <b><a href="/docs/linux/man/2-set_tid_address/">set_tid_address</a></b>(2) and the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_CHILD_CLEARTID</b> flag, in the location pointed to by <i>addrp</i>.</p>
<p>This feature is available only if the kernel is built with the <b>CONFIG_CHECKPOINT_RESTORE</b> option enabled.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>addrp</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p> <h2>CAVEATS</h2>
<p>Note that since the <b>prctl</b>() system call does not have a compat implementation for the AMD64 x32 and MIPS n32 ABIs, and the kernel writes out a pointer using the kernel's pointer size, this operation expects a user-space buffer of 8 (not 4) bytes on these ABIs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
