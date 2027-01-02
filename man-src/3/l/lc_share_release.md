---
title: "lc_share_release(3)"
name: "lc_share_release"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_share_release/"
description: "lc_share, lc_unshare – share and unshare files over multicast"
---

<p>lc_share, lc_unshare – share and unshare files over multicast</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
lc_share_t *lc_share(lc_ctx_t *lctx, mdex_t *mdex, unsigned int ifx,
                lc_stat_t *stats, lc_sync_options_t *opt, int flags);
void lc_unshare(lc_share_t *share);
lc_share_t *lc_share_acquire(lc_share_t *share);
void lc_share_release(lc_share_t *share);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_share</b> function shares the objects indexed in <b>mdex</b> on the interface given by <b>ifx</b>. If ifx is zero, the files are shared on all multicast-capable interfaces.</p>
<p><b>lc_share</b> starts MLD snooping (see IETF RFC 3810). When a join on a new IPv6 multicast group is detected, this is checked against the index provided by <i>mdex</i>. If a matching object is found, this is added to the sending queue, and the data for this object continues to be sent until MLD reports that there are no more listeners for this group.</p>
<p>The data sent is encoded using RaptorQ Forward Error Correction (see IETF RFC 6330), using the LCRQ library.</p>
<p>If <i>stats</i> is not NULL, transfer statistics will be returned in this structure.</p>
<p><i>opt</i> is not used, at present, and must be NULL for compatibility with future versions.</p>
<p>The <i>flags</i> argument is the bitwise OR of zero of more of the following flags:</p>
<dl> 
<dt><b>LC_SHARE_LOOPBACK</b></dt> 
<dd>Set the loopback option <i>IPV6_MULTICAST_LOOP</i> on the sending socket.</dd>
</dl>
<p>The <b>lc_share_acquire</b> function increments the reader count on the <i>share</i> object. The object will not be freed until the reader count is zero. This is useful for keeping track of readers in a multithreaded program.</p>
<p><b>lc_share_release</b> decrements the reader count on the <i>share</i> object. If the number of readers is zero, the object will be freed.</p> <h2>RETURN VALUE</h2>
<p><b>lc_share</b>() returns a pointer to a <i>lc_share_t</i> handle, which should be freed by passing to <b>lc_unshare</b>() when done. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The <b>lc_unshare</b>() function returns no value, and preserves <i>errno</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTSUP</b></dt> 
<dd><b>lc_share</b>() is not supported with your current configuration. This error occurs when the librecast library is built without MLD support.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p>
<p><b>EACCES</b> Permission to create a socket of the specified type and/or protocol is denied.</p> <h2>NOTES</h2>
<p><b>lc_share</b> uses MLD snooping from libmld to detect which multicast groups are active, which uses a raw socket. On Linux, creating a raw socket requires <b>CAP_NET_RAW</b>. See <b><a href="/docs/linux/man/7-capabilities/">Capabilities</a></b>(7). On *BSD the creation of a raw socket is restricted to the superuser. An application can drop these privileges after calling <b>lc_share</b>.</p>
<p>To restrict syncing to a particular network interface, call <b>lc_ctx_ifx</b>(3) to set the default interface for the Librecast context before calling the appropriate sync function.</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new</b>(3), <b>lc_ctx_ifx</b>(3), <b>mdex_init</b>(3), <b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3), <b>lcrq</b>(7)</p>
