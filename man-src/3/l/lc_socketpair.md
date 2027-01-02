---
title: "lc_socketpair(3)"
name: "lc_socketpair"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_socketpair/"
description: "lc_socketpair – create a pair of connected Librecast sockets"
---

<p>lc_socketpair – create a pair of connected Librecast sockets</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
int lc_socketpair(lc_ctx_t *ctx, lc_socket_t *sock[2]);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_socketpair</b>() creates a pair of connected Librecast sockets.</p>
<p>Call <b>lc_socket_close</b>(3) when done.</p>
<p>Sockets can also be freed by a call to <b>lc_ctx_free</b>(3) on the Librecast context which will free the context and all associated sockets and channels.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>lc_socketpair</b>() can fail with the following errors:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory. Possibly, the application hit the <b>RLIMIT_AS</b> or <b>RLIMIT_DATA</b> limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd>
</dl>
<p><b>lc_socketpair</b>() can also fail with any of the errors described in <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b>lc_socket_new</b>(3), <b>lc_channel_new</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_setopt</b>(3), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2)</p>
