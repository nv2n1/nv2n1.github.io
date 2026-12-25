---
title: "PR_SET_KEEPCAPS(2)"
name: "pr_set_keepcaps"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_keepcaps/"
description: "pr_set_keepcaps – set the state of the \"keep capabilities\" flag"
---

<p>PR_SET_KEEPCAPS – set the state of the &quot;keep capabilities&quot; flag</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_KEEPCAPS, long state);</code></pre><h2>DESCRIPTION</h2>
<p>Set the state of the calling thread's &quot;keep capabilities&quot; flag. The effect of this flag is described in <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7). <i>state</i> must be either <b>0L</b> (clear the flag) or <b>1L</b> (set the flag). The &quot;keep capabilities&quot; value will be reset to 0 on subsequent calls to <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>state</i> is not a valid value.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller's <b>SECBIT_KEEP_CAPS_LOCKED</b> flag is set (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.18.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_keepcaps/">PR_GET_KEEPCAPS</a></b>(2const)</p>
