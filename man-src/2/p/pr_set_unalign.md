---
title: "PR_SET_UNALIGN(2)"
name: "pr_set_unalign"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_unalign/"
description: "pr_set_unalign – set unaligned access control bits"
---

<p>PR_SET_UNALIGN – set unaligned access control bits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_UNALIGN, unsigned long flag);</code></pre><h2>DESCRIPTION</h2>
<p>Set unaligned access control bits to <i>arg2</i>.</p>
<p>Pass <b>PR_UNALIGN_NOPRINT</b> to silently fix up unaligned user accesses, or <b>PR_UNALIGN_SIGBUS</b> to generate <b>SIGBUS</b> on unaligned user access.</p>
<p>Alpha also supports an additional flag with the value of 4 and no corresponding named constant, which instructs kernel to not fix up unaligned accesses (it is analogous to providing the <b>UAC_NOFIX</b> flag in <b>SSI_NVPAIRS</b> operation of the <b>setsysinfo</b>() system call on Tru64).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>flag</i> is not a valid value.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Only on:</p>
<dl> 
<dt>•</dt> 
<dd>ia64, since Linux 2.3.48</dd> 
<dt>•</dt> 
<dd>parisc, since Linux 2.6.15</dd> 
<dt>•</dt> 
<dd>PowerPC, since Linux 2.6.18</dd> 
<dt>•</dt> 
<dd>Alpha, since Linux 2.6.22</dd> 
<dt>•</dt> 
<dd>sh, since Linux 2.6.34</dd> 
<dt>•</dt> 
<dd>tile, since Linux 3.12</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_unalign/">PR_GET_UNALIGN</a></b>(2const)</p>
