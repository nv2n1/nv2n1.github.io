---
title: "lc_memsync(3)"
name: "lc_memsync"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_memsync/"
description: "lc_memsync – synchronize two memory areas"
---

<p>lc_memsync – synchronize two memory areas</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/sync.h&gt;
int lc_memsync(void *dst, void *src, const size_t n, q_t *q
               lc_stat_t *stats, lc_sync_options_t *opt, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_memsync</b> function synchronizes two non-overlapping memory areas of size <i>n</i> bytes using merkle tree comparison, overwriting <i>dst</i> with bytes from <i>src</i>.</p>
<p>If <i>q</i> is not NULL, it must point to a queue <i>q_t</i> structure previously initialized with <b>q_init</b>(3). This queue will have jobs enqueued to build the trees. This is normally used in conjunction with a threadpool created with <b>q_pool_create</b>(3) with threads all calling <b>q_job_seek</b>(3).</p>
<p>If <i>q</i> is NULL, the creation and destruction of a queue and threadpool will be handled automatically.</p>
<p>If <i>stats</i> is not NULL, transfer statistics will be returned in this structure.</p>
<p><i>opt</i> is not used, at present, and must be NULL for compatibility with future versions.</p>
<p><i>flags</i> is not used, at present, and must be zero for compatibility with future versions.</p> <h2>RETURN VALUE</h2>
<p><b>lc_memsync</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p> <h2>SEE ALSO</h2>
<p><b>q_init</b>(3), <b>q_free</b>(3), <b>q_pool_create</b>(3)</p>
