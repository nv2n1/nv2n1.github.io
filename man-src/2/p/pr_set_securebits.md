---
title: "PR_SET_SECUREBITS(2)"
name: "pr_set_securebits"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_securebits/"
description: "pr_set_securebits – set the \"securebits\" flags of the calling thread"
---

<p>PR_SET_SECUREBITS – set the &quot;securebits&quot; flags of the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_SECUREBITS, unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p>Set the &quot;securebits&quot; flags of the calling thread to the value supplied in <i>flags</i>. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is not a valid value.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_SETPCAP</b> capability, or tried to unset a &quot;locked&quot; flag, or tried to set a flag whose corresponding locked flag was set (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.26.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_securebits/">PR_GET_SECUREBITS</a></b>(2const), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
