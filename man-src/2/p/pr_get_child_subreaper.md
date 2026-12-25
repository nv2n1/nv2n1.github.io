---
title: "PR_GET_CHILD_SUBREAPER(2)"
name: "pr_get_child_subreaper"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_get_child_subreaper/"
description: "pr_get_child_subreaper – get the \"child subreaper\" attribute of the calling process"
---

<p>PR_GET_CHILD_SUBREAPER – get the &quot;child subreaper&quot; attribute of the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_GET_CHILD_SUBREAPER, int *isset);</code></pre><h2>DESCRIPTION</h2>
<p>Return the &quot;child subreaper&quot; setting of the caller, in the location pointed to by <i>isset</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>isset</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_child_subreaper/">PR_SET_CHILD_SUBREAPER</a></b>(2const)</p>
