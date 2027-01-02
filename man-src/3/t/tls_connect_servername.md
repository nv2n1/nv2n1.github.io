---
title: "tls_connect_servername(3)"
name: "tls_connect_servername"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_connect_servername/"
description: "tls_connect, tls_connect_fds, tls_connect_servername, tls_connect_socket, tls_connect_cbs – instruct a TLS client to establish a connection"
---

<p><code>tls_connect</code>, <code>tls_connect_fds</code>, <code>tls_connect_servername</code>, <code>tls_connect_socket</code>, <code>tls_connect_cbs</code> – instruct a TLS client to establish a connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
int
tls_connect(struct tls *ctx, const char *host, const char *port);
int
tls_connect_fds(struct tls *ctx, int fd_read, int fd_write, const char *servername);
int
tls_connect_servername(struct tls *ctx, const char *host, const char *port, const char *servername);
int
tls_connect_socket(struct tls *ctx, int s, const char *servername);
int
tls_connect_cbs(struct tls *ctx, ssize_t (*tls_read_cb)(struct tls *ctx, void *buf, size_t buflen, void *cb_arg), ssize_t (*tls_write_cb)(struct tls *ctx, const void *buf, size_t buflen, void *cb_arg), void *cb_arg, const char *servername);</code></pre><h2>DESCRIPTION</h2>
<p>After creating a TLS client context with tls_client(3) and configuring it with tls_configure(3), a client connection is initiated by calling <code>tls_connect</code>(). This function will create a new socket, connect to the specified <var>host</var> and <var>port</var>, and then establish a secure connection. The <var>port</var> may be numeric or a service name. If it is <code>NULL</code>, then a <var>host</var> of the format &quot;hostname:port&quot; is permitted. The name to use for verification is inferred from the <var>host</var> value.</p>
<p>The <code>tls_connect_servername</code>() function has the same behaviour, however the name to use for verification is explicitly provided, for the case where the TLS server name differs from the DNS name.</p>
<p>An already existing socket can be upgraded to a secure connection by calling <code>tls_connect_socket</code>().</p>
<p>Alternatively, a secure connection can be established over a pair of existing file descriptors by calling <code>tls_connect_fds</code>().</p>
<p>Calling <code>tls_connect_cbs</code>() allows read and write callback functions to handle data transfers. The specified cb_arg parameter is passed back to the functions, and can contain a pointer to any caller-specified data.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_accept_socket(3), tls_client(3), tls_close(3), tls_config_ocsp_require_stapling(3), tls_configure(3), tls_handshake(3), tls_init(3)</p> <h2>HISTORY</h2>
<p><code>tls_connect</code>() and <code>tls_connect_socket</code>() appeared in OpenBSD 5.6 and got their final names in OpenBSD 5.7.</p>
<p><code>tls_connect_fds</code>() and <code>tls_connect_servername</code>() appeared in OpenBSD 5.7 and <code>tls_connect_cbs</code>() in OpenBSD 6.1.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt; <br/> Reyk Floeter &lt;<a href="mailto:reyk@openbsd.org">reyk@openbsd.org</a>&gt;</p>
<p><code>tls_connect_cbs</code>() was written by Tobias Pape &lt;<a href="mailto:tobias@netshed.de">tobias@netshed.de</a>&gt;.</p>
