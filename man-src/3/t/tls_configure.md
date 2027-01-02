---
title: "tls_configure(3)"
name: "tls_configure"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_configure/"
description: "tls_client, tls_server, tls_configure, tls_reset, tls_free – configure a TLS connection"
---

<p><code>tls_client</code>, <code>tls_server</code>, <code>tls_configure</code>, <code>tls_reset</code>, <code>tls_free</code> – configure a TLS connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
struct tls *
tls_client(void);
struct tls *
tls_server(void);
int
tls_configure(struct tls *ctx, struct tls_config *config);
void
tls_free(struct tls *ctx);
void
tls_reset(struct tls *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>A TLS connection is represented as a <var>struct tls</var> object called a “context”. A new context is created by either the <code>tls_client</code>() or <code>tls_server</code>() functions. <code>tls_client</code>() is used in TLS client programs, <code>tls_server</code>() in TLS server programs.</p>
<p>The context can then be configured with the function <code>tls_configure</code>(). The same <var>tls_config</var> object can be used to configure multiple contexts.</p>
<p>After configuration, tls_connect(3) can be called on objects created with <code>tls_client</code>(), and tls_accept_socket(3) on objects created with <code>tls_server</code>().</p>
<p>After use, a TLS context should be closed with tls_close(3), and then freed by calling <code>tls_free</code>(). If <code>tls_free</code>() is called with an argument of <code>NULL</code>, no action occurs.</p>
<p>A TLS context can be reset by calling <code>tls_reset</code>(), allowing for it to be reused. This is essentially equivalent to calling <code>tls_free</code>(), followed by a call to the same function that was used to originally allocate the TLS context.</p> <h2>RETURN VALUES</h2>
<p><code>tls_client</code>() and <code>tls_server</code>() return <code>NULL</code> on error or an out of memory condition.</p>
<p><code>tls_configure</code>() returns 0 on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_accept_socket(3), tls_config_new(3), tls_connect(3), tls_init(3)</p> <h2>HISTORY</h2>
<p>These functions appeared in OpenBSD 5.6 and got their final names in OpenBSD 5.7.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt;</p>
