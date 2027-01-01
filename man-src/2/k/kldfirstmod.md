---
title: "kldfirstmod(2)"
name: "kldfirstmod"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kldfirstmod/"
description: "kldfirstmod – return first module id from the kld file specified"
---

<p><code>kldfirstmod</code> – return first module id from the kld file specified</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/linker.h&gt;
int
kldfirstmod(int fileid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kldfirstmod</code>() system call returns the module id pertaining to the first module referenced by <var>fileid</var>.</p> <h2>RETURN VALUES</h2>
<p>The <code>kldfirstmod</code>() will return the id of the first module referenced by <var>fileid</var> or 0 if there are no references.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The kld file referenced by <var>fileid</var> was not found.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kldfind(2), kldload(2), kldnext(2), kldstat(2), kldsym(2), kldunload(2), modfind(2), modfnext(2), modnext(2), modstat(2), kld(4), kldstat(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> interface first appeared in FreeBSD 3.0.</p>
