---
title: "PR_SET_THP_DISABLE(2)"
name: "pr_set_thp_disable"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_thp_disable/"
description: "pr_set_thp_disable – set the state of the \"THP disable\" flags for the calling thread"
---

<p>PR_SET_THP_DISABLE – set the state of the &quot;THP disable&quot; flags for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_THP_DISABLE, long thp_disable, unsigned long flags,
          0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Set the state of the &quot;THP disable&quot; flags for the calling thread. If <i>thp_disable</i> has a nonzero value, the THP disable flag is set according to the value of <i>flags</i>, otherwise it is cleared.</p>
<p>This <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) provides a method for disabling transparent huge pages for jobs where the code cannot be modified, and using a <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) hook with <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) is not an option (i.e., statically allocated data). The setting of the &quot;THP disable&quot; flags is inherited by a child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>The behavior depends on the value of <i>flags</i>:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>The <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) call will disable THPs completely for the process, irrespective of global THP controls or <b>MADV_COLLAPSE</b>.</dd> 
<dt><b>PR_THP_DISABLE_EXCEPT_ADVISED</b></dt> 
<dd>The <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) call will disable THPs for the process except when the usage of THPs is advised. Consequently, THPs will only be used when:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Global THP controls are set to &quot;always&quot; or &quot;madvise&quot; and <i>madvise(..., MADV_HUGEPAGE)</i> or <i>madvise(..., MADV_COLLAPSE)</i> is used.</dd> 
<dt>•</dt> 
<dd>Global THP controls are set to &quot;never&quot; and <i>madvise(..., MADV_COLLAPSE)</i> is used. This is the same behavior as if THPs would not be disabled on a process level.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.15.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_thp_disable/">PR_GET_THP_DISABLE</a></b>(2const)</p>
