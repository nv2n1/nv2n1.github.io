---
title: "SSL_get_peer_addr(3)"
name: "ssl_get_peer_addr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_peer_addr/"
description: "SSL_get_peer_addr – obtain the peer address of a QUIC connection"
---

<p>SSL_get_peer_addr – obtain the peer address of a QUIC connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_get_peer_addr(SSL *ssl, BIO_ADDR *peer_addr);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_peer_addr()</b> retrieves the peer address of a QUIC connection and stores it into the <b>BIO_ADDR</b> structure pointed to by <i>peer_addr</i>. The caller must supply a valid <b>BIO_ADDR</b> object which will be filled in on success.</p>
<p>This function is only meaningful when called on an SSL object which represents a QUIC connection or stream. It is not valid for non-QUIC SSL objects.</p> <h2>NOTES</h2>
<p>The peer address identifies the remote endpoint of a QUIC connection. For UDP sockets used by QUIC, the kernel does not maintain a connected peer in the same sense as for TCP. Instead, the peer address is tracked in the QUIC connection state. <b>SSL_get_peer_addr()</b> provides a way to obtain this address information from OpenSSL.</p>
<p>The <b>BIO_ADDR</b> type is an OpenSSL abstraction which can represent both IPv4 and IPv6 socket addresses. Applications can get the address family via the <b>BIO_ADDR</b>(3) API.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_peer_addr()</b> returns 1 on success. On failure, or if called on an SSL object which is not a QUIC SSL object, 0 is returned and <i>peer_addr</i> is left unchanged.</p> <h2>SEE ALSO</h2>
<p><b>SSL_accept_connection</b>(3), <b>SSL_accept_stream</b>(3), <b>BIO_ADDR</b>(3)</p> <h2>HISTORY</h2>
<p>This function was added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
