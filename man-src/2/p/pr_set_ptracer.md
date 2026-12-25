---
title: "PR_SET_PTRACER(2)"
name: "pr_set_ptracer"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_ptracer/"
description: "pr_set_ptracer – allow processes to ptrace(2) the calling process"
---

<p>PR_SET_PTRACER – allow processes to <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_PTRACER, long pid);</code></pre><h2>DESCRIPTION</h2>
<p>This is meaningful only when the Yama LSM is enabled and in mode 1 (&quot;restricted ptrace&quot;, visible via <i>/proc/sys/kernel/yama/ptrace_scope</i>).</p>
<p>When a &quot;ptracer process ID&quot; is passed in <i>pid</i>, the caller is declaring that the ptracer process can <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) the calling process as if it were a direct process ancestor.</p>
<p>Each <b>PR_SET_PTRACER</b> operation replaces the previous &quot;ptracer process ID&quot;.</p>
<p>Employing <b>PR_SET_PTRACER</b> with <i>pid</i> set to 0 clears the caller's &quot;ptracer process ID&quot;. If <i>pid</i> is <b>PR_SET_PTRACER_ANY</b>, the ptrace restrictions introduced by Yama are effectively disabled for the calling process.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>pid</i> is not 0, <b>PR_SET_PTRACER_ANY</b>, nor the PID of an existing process.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
<p>For further information, see the kernel source file <i>Documentation/admin-guide/LSM/Yama.rst</i>.</p>
