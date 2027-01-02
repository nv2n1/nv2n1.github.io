---
title: "lc_socket_close(3)"
name: "lc_socket_close"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_socket_close/"
description: "lc_socket_new, lc_socket_close – create and free Librecast sockets"
---

<p>lc_socket_new, lc_socket_close – create and free Librecast sockets</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
lc_socket_t *lc_socket_new(lc_ctx_t *ctx);
void lc_socket_close(lc_socket_t *sock);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p><b>lc_socket_new</b>() creates a new Librecast socket. Call <b>lc_socket_close</b>(3) when done.</p>
<p>Sockets can also be freed by a call to <b>lc_ctx_free</b>(3) on the Librecast context which will free the context and all associated sockets and channels.</p>
<p><b>lc_socket_free</b>() closes and frees a Librecast socket created with <b>lc_socket_new</b>(3)</p> <h2>RETURN VALUE</h2>
<p><b>lc_socket_new</b>() returns a pointer to a <i>lc_socket_t</i> handle. On error returns NULL and sets <i>errno<i>.</i></i></p>
<p>The <b>lc_socket_close</b>() function returns no value.</p> <h2>ERRORS</h2>
<p><b>lc_socket_new</b>() can fail with the following errors:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory. Possibly, the application hit the <b>RLIMIT_AS</b> or <b>RLIMIT_DATA</b> limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd>
</dl>
<p><b>lc_socket_new</b>() could also fail with any of the errors listed in <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) or <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b>lc_channel_new</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_setopt</b>(3), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2)</p>
