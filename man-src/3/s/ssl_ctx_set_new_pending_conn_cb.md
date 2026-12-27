---
title: "SSL_CTX_set_new_pending_conn_cb(3)"
name: "ssl_ctx_set_new_pending_conn_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_new_pending_conn_cb/"
description: "SSL_CTX_set_new_pending_conn_cb, SSL_set_new_pending_conn_cb_fn – callback function to report creation of QUIC connection SSL objects"
---

<p>SSL_CTX_set_new_pending_conn_cb, SSL_set_new_pending_conn_cb_fn – callback function to report creation of QUIC connection SSL objects</p> <h2>SYNOPSIS</h2>
<pre><code> typedef int (*SSL_set_new_pending_conn_cb_fn)(SSL_CTX *c, SSL *new_ssl,
                                               void *arg);
 void SSL_CTX_set_new_pending_conn_cb(SSL_CTX *c,
                                     SSL_set_new_pending_conn_cb_fn *f,
                                     void *arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_new_pending_conn_cb()</b> sets the new_pending_conn callback function and associated application data argument <i>arg</i>. When using the QUIC transport, TLS handshake processing may occur independently from the thread which accepts the connection that the handshake is establishing. As such, <b>SSL</b> objects representing the connection may be allocated and initialized prior to a call to <b>SSL_accept_connection()</b>. This registered callback may be used to decorate the preallocated <b>SSL</b> object or create other associations with its parent <b>SSL</b> prior to a call to <b>SSL_accept_connection()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_new_pending_conn_cb()</b> returns no value.</p>
<p><b>SSL_set_new_pending_conn_cb_fn()</b> returns an integer value. A return value of 0 indicates that the QUIC stack must discard this newly created <b>SSL</b> object, implying that the associated new connection will not be available for handling on a subsequent call to <b>SSL_accept_connection()</b>. A nonzero return value is treated as success, allowing the new connection to be enqueued to the accept queue.</p> <h2>SEE ALSO</h2>
<p><b>SSL_set_ex_data</b>(3)</p> <h2>NOTES</h2>
<p>Callbacks in QUIC connections have some limitations to them that should be taken into consideration when writing an application.</p>

<p>QUIC connections may begin processing prior to when an application calls <b>SSL_accept_connection()</b> on them. As such, it may occur that callbacks are delivered to applications' registered TLS callbacks prior to those SSL objects being returned in <b>SSL_accept_connection()</b>. Applications should expect this possibility.</p><p>In particular no references should be held on SSL objects passed to callbacks for QUIC connections until such time as they are returned through a call to SSL_accept_connection.</p> <h2>HISTORY</h2>
<p><b>SSL_CTX_set_new_pending_conn_cb()</b> was added in OpenSSL 3.5</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
