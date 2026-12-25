---
title: "PR_GET_ENDIAN(2)"
name: "pr_get_endian"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_endian/"
description: "pr_get_endian – get the endianness of the calling process"
---

<p>PR_GET_ENDIAN – get the endianness of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_ENDIAN, int *endianness);</code></pre><h2>DESCRIPTION</h2>
<p>Return the endianness of the calling process, in the location pointed to by <i>endianness</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>endianness</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. PowerPC only.</p> <h2>HISTORY</h2>
<p>Linux 2.6.18 (PowerPC).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_endian/">PR_SET_ENDIAN</a></b>(2const)</p>
