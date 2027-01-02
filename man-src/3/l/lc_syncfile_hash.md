---
title: "lc_syncfile_hash(3)"
name: "lc_syncfile_hash"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_syncfile_hash/"
description: "lc_sync, lc_syncfile – synchronize memory or files over multicast"
---

<p>lc_sync, lc_syncfile – synchronize memory or files over multicast</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/sync.h&gt;
ssize_t lc_sync(lc_ctx_t *lctx, unsigned char *hash, void *data, const size_t len,
                q_t *q, lc_stat_t *stats, lc_sync_options_t *opt, int flags);
ssize_t lc_syncfile(lc_ctx_t *lctx, unsigned char *hash, const char *pathname,
                q_t *q, lc_stat_t *stats, lc_sync_options_t *opt, int flags);
ssize_t lc_syncfilehash(lc_ctx_t *lctx, unsigned char *hash, const char *dst,
                q_t *q, lc_stat_t *stats, lc_sync_options_t *opt, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_sync</b>() function synchronizes the memory area pointed to by <i>data</i> of length <i>len</i> with data fetched from the network.</p>
<p>The <b>lc_syncfile</b>() function synchronizes the file at <i>pathname</i> with with data fetched from the network. The file will be created if it does not exist.</p>
<p>The <b>lc_syncfile_hash</b>() function synchronizes the file at <i>pathname</i> with with data fetched from the network. The file will be created if it does not exist. If a trailing slash is present it is parsed and removed before calling <b>lc_syncfile</b>(3). Similar to <b>rsync</b>(3), the presence of a trailing slash on the source directory indicates that the directories synced are at the same level. The absence of a trailing slash on the source will cause the directory to be created as a subdirectory on the destination.</p>
<p><i>hash</i> is used to create the multicast address from which to fetch the merkle tree of the source data. This tree is compared to the merkle tree of the memory at <i>data</i> to find which chunks differ, and these chunks are fetched from the network using their hashes to create the multicast source addresses.</p>
<p><i>lctx</i> is a Librecast context, created with <b>lc_ctx_new</b>(3).</p>
<p>If <i>q</i> is not NULL, it must point to a queue <i>q_t</i> structure previously initialized with <b>q_init</b>(3). This queue will have jobs enqueued to build the tree. This is normally used in conjunction with a threadpool created with <b>q_pool_create</b>(3) with threads all calling <b>q_job_seek</b>(3).</p>
<p>If <i>q</i> is NULL, the creation and destruction of a queue and threadpool will be handled automatically.</p>
<p>If <i>stats</i> is not NULL, transfer statistics will be returned in this structure.</p>
<p><i>opt</i> is not used, at present, and must be NULL for compatibility with future versions.</p>
<p><i>flags</i> is not used, at present, and must be zero for compatibility with future versions.</p> <h2>RETURN VALUE</h2>
<p>These calls return the number of bytes received, or -1 if an error occurred. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p>
<p><b>EACCES</b> Permission to create a socket of the specified type and/or protocol is denied.</p>
<p><b>lc_syncfile</b>() can also fail with any of the errors for <b>lc_mmapfile</b>(3).</p> <h2>NOTES</h2>
<p>To restrict syncing to a particular network interface, call <b>lc_ctx_ifx</b>(3) to set the default interface for the Librecast context before calling the appropriate sync function.</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new</b>(3), <b>lc_ctx_ifx</b>(3), <b>lc_mmapfile</b>(3), <b>lc_share</b>(3), <b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_add</b>(3), <b>mdex_addfile</b>(3), <b>mdex_alias</b>(3), <b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3), <b>lcrq</b>(7)</p>
