---
title: "PR_SET_ENDIAN(2)"
name: "pr_set_endian"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_endian/"
description: "pr_set_endian – set endianness of the calling process"
---

<p>PR_SET_ENDIAN – set endianness of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_ENDIAN, long endianness);</code></pre><h2>DESCRIPTION</h2>
<p>Set the endianness of the calling process to the value given in <i>endianness</i>, which should be one of the following: <b>PR_ENDIAN_BIG</b>, <b>PR_ENDIAN_LITTLE</b>, or <b>PR_ENDIAN_PPC_LITTLE</b> (PowerPC pseudo little endian).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>endianness</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. PowerPC only.</p> <h2>HISTORY</h2>
<p>Linux 2.6.18 (PowerPC).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_endian/">PR_GET_ENDIAN</a></b>(2const)</p>
