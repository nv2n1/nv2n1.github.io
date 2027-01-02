---
title: "lc_ctx_ifx(3)"
name: "lc_ctx_ifx"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_ctx_ifx/"
description: "lc_ctx_ifx – set default interface for sockets and channels created with this context"
---

<p>lc_ctx_ifx – set default interface for sockets and channels created with this context</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
void lc_ctx_ifx(lc_ctx_t *ctx, unsigned int ifx);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_ctx_ifx</b> function sets the default interface to <i>ifx</i> for subsequent sockets and channels created with context <i>ctx</i>. A value of 0 for <i>ifx</i> means all interfaces.</p> <h2>RETURN VALUE</h2>
<p>The <b>lc_ctx_ifx</b>() function returns no value.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_ctx_new</b>(3), <b>lc_ctx_free</b>(3), <b>lc_socket_new</b>(3), <b>lc_channel_new</b>(3)</p>
