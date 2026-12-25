---
title: "PR_GET_TAGGED_ADDR_CTRL(2)"
name: "pr_get_tagged_addr_ctrl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_tagged_addr_ctrl/"
description: "pr_get_tagged_addr_ctrl – get the tagged address mode for the calling thread"
---

<p>PR_GET_TAGGED_ADDR_CTRL – get the tagged address mode for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_TAGGED_ADDR_CTRL, 0L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the current tagged address mode for the calling thread.</p>
<p>The call returns a nonnegative value describing the current tagged address mode, encoded in the same way as the <i>mode</i> argument of <b><a href="/docs/linux/man/2-pr_set_tagged_addr_ctrl/">PR_SET_TAGGED_ADDR_CTRL</a></b>(2const).</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>This feature is disabled or unsupported by the kernel, or disabled via <i>/proc/sys/abi/tagged_addr_disabled</i>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/proc/sys/abi/tagged_addr_disabled</i></dt> 

</dl> <h2>STANDARDS</h2>
<p>Linux. arm64 only.</p> <h2>HISTORY</h2>
<p>Linux 5.4 (arm64).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_tagged_addr_ctrl/">PR_SET_TAGGED_ADDR_CTRL</a></b>(2const)</p>
<p>For more information, see the kernel source file <i>Documentation/arm64/tagged-address-abi.rst</i>.</p>
