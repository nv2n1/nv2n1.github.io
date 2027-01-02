---
title: "lc_recvchunk(3)"
name: "lc_recvchunk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_recvchunk/"
description: "lc_recvtree, lc_recvchunk – receive data over multicast"
---

<p>lc_recvtree, lc_recvchunk – receive data over multicast</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/sync.h&gt;
ssize_t lc_recvtree(lc_ctx_t *lctx, unsigned char *hash, mtree_t *tree,
                    lc_stat_t *stats, lc_sync_options_t *opt, int flags);
ssize_t lc_recvchunk(lc_ctx_t *lctx, unsigned char *hash, void *data, const size_t len,
                    lc_stat_t *stats, lc_sync_options_t *opt, int flags);
ssize_t lc_recvdir(lc_ctx_t *lctx, unsigned char *hash, net_tree_t **dir,
                    lc_stat_t *stats, lc_sync_options_t *opt, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>Each of these functions receives data over multicast by joining the librecast channel formed from the supplied <i>hash</i>.</p>
<p>The <b>lc_recvtree</b> function receives the merkle tree structure from channel <i>hash</i> into <i>tree</i>.</p>
<p>The <b>lc_recvchunk</b> function receives a chunk of data of length <i>len</i> (which can be fragmented over several packets) from channel <i>hash</i>, writing it into the memory pointed to by <i>data</i>.</p>
<p>The <b>lc_recvdir</b> function is a wrapper for <b>lc_recvtree</b>(3) which returns -1 and sets <i>errno</i> to <b>ENOTDIR</b> if the object received is not a directory.</p>
<p>If <i>stats</i> is not NULL, transfer statistics will be returned in this structure.</p>
<p><i>opt</i> is not used, at present, and must be NULL for compatibility with future versions.</p>
<p><i>flags</i> is not used, at present, and must be zero for compatibility with future versions.</p> <h2>RETURN VALUE</h2>
<p>These calls return the number of bytes received, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p>
<p><b>ENOTDIR</b> Not a directory.</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new(3),</b> <b>lc_share</b>(3), <b>lc_sendtree</b>(3), <b>lc_sendchunk</b>(3)</p>
