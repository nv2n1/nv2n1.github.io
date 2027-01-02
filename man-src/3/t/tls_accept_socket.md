---
title: "tls_accept_socket(3)"
name: "tls_accept_socket"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_accept_socket/"
description: "tls_accept_socket, tls_accept_fds, tls_accept_cbs – accept an incoming client connection in a TLS server"
---

<p><code>tls_accept_socket</code>, <code>tls_accept_fds</code>, <code>tls_accept_cbs</code> – accept an incoming client connection in a TLS server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
int
tls_accept_socket(struct tls *tls, struct tls **cctx, int socket);
int
tls_accept_fds(struct tls *tls, struct tls **cctx, int fd_read, int fd_write);
int
tls_accept_cbs(struct tls *tls, struct tls **cctx, ssize_t (*tls_read_cb)(struct tls *ctx, void *buf, size_t buflen, void *cb_arg), ssize_t (*tls_write_cb)(struct tls *ctx, const void *buf, size_t buflen, void *cb_arg), void *cb_arg);</code></pre><h2>DESCRIPTION</h2>
<p>After creating a TLS server context <var>tls</var> with tls_server(3) and configuring it with tls_configure(3), a server can accept a new client connection by calling <code>tls_accept_socket</code>() on an already established socket connection.</p>
<p>Alternatively, a new client connection can be accepted over a pair of existing file descriptors by calling <code>tls_accept_fds</code>().</p>
<p>Calling <code>tls_accept_cbs</code>() allows read and write callback functions to handle data transfers. The specified <var>cb_arg</var> parameter is passed back to the functions, and can contain a pointer to any caller-specified data.</p>
<p>All these functions create a new context suitable for reading and writing and return it in *<var>cctx</var>.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success or -1 on error.</p> <h2>SEE ALSO</h2>
<p>tls_close(3), tls_config_set_session_id(3), tls_configure(3), tls_connect(3), tls_init(3), tls_server(3)</p> <h2>HISTORY</h2>
<p><code>tls_accept_socket</code>() appeared in OpenBSD 5.6 and got its final name in OpenBSD 5.7.</p>
<p><code>tls_accept_fds</code>() appeared in OpenBSD 5.8 and <code>tls_accept_cbs</code>() in OpenBSD 6.1.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt;</p>
<p><code>tls_accept_cbs</code>() was written by Tobias Pape &lt;<a href="mailto:tobias@netshed.de">tobias@netshed.de</a>&gt;.</p>
