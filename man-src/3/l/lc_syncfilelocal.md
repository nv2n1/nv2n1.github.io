---
title: "lc_syncfilelocal(3)"
name: "lc_syncfilelocal"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_syncfilelocal/"
description: "lc_syncfilelocal – synchronize two local files"
---

<p>lc_syncfilelocal – synchronize two local files</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/sync.h&gt;
int lc_syncfilelocal(const char *dst, const char *src, q_t *q
        lc_stat_t *stats, lc_sync_options_t *opt, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_syncfilelocal</b>() function synchronizes the file at <i>dst</i> with the file at <i>src</i> by overwriting <i>dst</i> with bytes from <i>src</i>. If <i>dst</i> does not exist, it is created.</p>
<p>If <i>q</i> is not NULL, it must point to a queue <i>q_t</i> structure previously initialized with <b>q_init</b>(3). This queue will have jobs enqueued to build the tree. This is normally used in conjunction with a threadpool created with <b>q_pool_create</b>(3) with threads all calling <b>q_job_seek</b>(3).</p>
<p>If <i>q</i> is NULL, the creation and destruction of a queue and threadpool will be handled automatically.</p>
<p>If <i>stats</i> is not NULL, transfer statistics will be returned in this structure.</p>
<p><i>opt</i> is not used, at present, and must be NULL for compatibility with future versions.</p>
<p>The <i>flags</i> argument is the bitwise OR of zero of more of the following flags:</p>
<dl> 
<dt><b>MDEX_RECURSE</b></dt> 
<dd>recursively index directories.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>lc_syncfilelocal</b>() function returns zero on success, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p>
<p><b>lc_syncfilelocal</b>() can also fail with any of the errors for <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) or <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b>lc_memsync</b>(3), <b>lc_sync</b>(3), <b>lc_syncfile</b>(3), <b>q_init</b>(3), <b>q_free</b>(3), <b>q_pool_create</b>(3), <b>q_pool_destroy</b>(3), <b>q_job_seek</b>(3), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)</p>
