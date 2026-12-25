---
title: "PR_SET_VMA(2)"
name: "pr_set_vma"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_vma/"
description: "pr_set_vma – set an attribute for virtual memory areas"
---

<p>PR_SET_VMA – set an attribute for virtual memory areas</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_VMA, long attr, unsigned long addr, unsigned long size,
          const char *_Nullable val);</code></pre><h2>DESCRIPTION</h2>
<p>Sets an attribute specified in <i>attr</i> for virtual memory areas starting from the address specified in <i>addr</i> and spanning the size specified in <i>size</i>. <i>val</i> specifies the value of the attribute to be set.</p>
<p>Note that assigning an attribute to a virtual memory area might prevent it from being merged with adjacent virtual memory areas due to the difference in that attribute's value.</p>
<p>Currently, <i>attr</i> must be one of:</p>
<dl> 
<dt><b>PR_SET_VMA_ANON_NAME</b></dt> 
<dd>Set a name for anonymous virtual memory areas. <i>val</i> should be a pointer to a null-terminated string containing the name. The name length including null byte cannot exceed 80 bytes. If <i>val</i> is NULL, the name of the appropriate anonymous virtual memory areas will be reset. The name can contain only printable ascii characters (<b><a href="/docs/linux/man/3-isprint/">isprint</a></b>(3)), except <b>'['</b>, <b>']'</b>, <b>'\'</b>, <b>'$'</b>, and <b>'`'</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>attr</i> is not a valid attribute.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.17.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
