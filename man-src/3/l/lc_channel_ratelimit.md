---
title: "lc_channel_ratelimit(3)"
name: "lc_channel_ratelimit"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_channel_ratelimit/"
description: "lc_ctx_ratelimit, lc_channel_ratelimit – set send/recv ratelimits"
---

<p>lc_ctx_ratelimit, lc_channel_ratelimit – set send/recv ratelimits</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
void lc_ctx_ratelimit(lc_ctx_t *ctx, size_t bps_out, size_t bps_in);
void lc_channel_ratelimit(lc_channel_t *chan, size_t bps_out, size_t bps_in);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_ctx_ratelimit</b> function sets the default ratelimits for subsequent sockets and channels created with context <i>ctx</i>.</p>
<p><i>bps_out</i> and <i>bps_in</i> specify the ratelimits in bits per second for outbound (send) and inbound (recv) respectively. These limits are applied to future sockets and channels created with <b>lc_socket_new</b>(3) and <b>lc_channel_new</b>(3). Existing sockets and channels are unaffected.</p>
<p><b>lc_channel_ratelimit</b>(3) sets the rate limits for channel <i>chan</i> similarly.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>NOTES</h2>
<p>Only the send limit is enforced at this time.</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new</b>(3), <b>lc_ctx_free</b>(3), <b>lc_socket_new</b>(3), <b>lc_channel_new</b>(3), <b>lc_channel_ratelimit</b>(3)</p>
