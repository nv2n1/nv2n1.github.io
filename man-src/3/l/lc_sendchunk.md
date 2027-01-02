---
title: "lc_sendchunk(3)"
name: "lc_sendchunk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_sendchunk/"
description: "lc_sendtree, lc_sendchunk – send data over multicast"
---

<p>lc_sendtree, lc_sendchunk – send data over multicast</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/sync.h&gt;
ssize_t lc_sendtree(lc_ctx_t *lctx, unsigned char *hash, const mtree_t *tree,
        lc_stat_t *stats, lc_sync_options_t *opt, int flags);
ssize_t lc_sendchunk(lc_ctx_t *lctx, unsigned char *hash, const void *data,
        const size_t len, lc_stat_t *stats, lc_sync_options_t *opt, int flags);
ssize_t lc_senddir(lc_ctx_t *lctx, unsigned char *hash, net_tree_t *dir,
        lc_stat_t *stats, lc_sync_options_t *opt, int flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>Each of these functions sends data over multicast on the librecast channel formed from the supplied <i>hash</i>. LCRQ (RaptorQ) encoding is used when sending. Trees, for which the length is not known by the receiver, include an OTI header (RaptorQ FEC Object Transmission Information header - see RFC 6330) with each packet.</p>
<p>Sending continues in a loop until the calling thread is cancelled.</p>
<p>The <b>lc_sendtree</b> function sends the merkle tree structure <i>tree</i> on channel <i>hash</i>. The <b>lc_sendchunk</b> function sends <i>len</i> bytes of <i>data</i>.</p>
<p>The <b>lc_senddir</b> function is a wrapper for <b>lc_sendtree</b>(3) which sends a directory object and adjusts the sending size to account for the directory data.</p>
<p>If <i>stats</i> is not NULL, transfer statistics will be returned in this structure.</p>
<p><i>opt</i> is not used, at present, and must be NULL for compatibility with future versions.</p>
<p>The <i>flags</i> argument is the bitwise OR of zero of more of the following flags:</p>
<dl> 
<dt><b>LC_SHARE_LOOPBACK</b></dt> 
<dd>Set the loopback option <i>IPV6_MULTICAST_LOOP</i> on the sending socket.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These calls return the number of bytes received, or -1 if an error occurred. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new(3),</b> <b>lc_share</b>(3), <b>lc_sendtree</b>(3), <b>lc_sendchunk</b>(3)</p>
