---
title: "utrace(2)"
name: "utrace"
section: "2"
letter: "u"
url: "/docs/linux/man/2-utrace/"
description: "utrace – insert user record in ktrace log"
---

<p><code>utrace</code> – insert user record in ktrace log</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;sys/uio.h&gt;
#include &lt;sys/ktrace.h&gt;
int
utrace(const void *addr, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a record to the process trace with information supplied by user. The record contains <var>len</var> bytes from memory pointed to by <var>addr</var>. This call only has an effect if the calling process is being traced.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Specified data length <var>len</var> was bigger than <code>KTR_USER_MAXLEN</code>.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>Insufficient memory to honor the request.</dd> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>Currently running kernel was compiled without ktrace(2) support (<code>options KTRACE</code>).</dd>
</dl> <h2>SEE ALSO</h2>
<p>kdump(1), ktrace(1), truss(1), ktrace(2), sysdecode_utrace(3)</p> <h2>HISTORY</h2>
<p>The <code>utrace</code>() system call first appeared in FreeBSD 2.2.</p>
