---
title: "SSL_set_wfd(3)"
name: "ssl_set_wfd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_wfd/"
description: "SSL_set_fd, SSL_set_rfd, SSL_set_wfd – connect the SSL object with a file descriptor"
---

<p>SSL_set_fd, SSL_set_rfd, SSL_set_wfd – connect the SSL object with a file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_set_fd(SSL *ssl, int fd);
 int SSL_set_rfd(SSL *ssl, int fd);
 int SSL_set_wfd(SSL *ssl, int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_fd()</b> sets the file descriptor <b>fd</b> as the input/output facility for the TLS/SSL (encrypted) side of <b>ssl</b>. <b>fd</b> will typically be the socket file descriptor of a network connection.</p>
<p>When performing the operation, a <b>socket BIO</b> is automatically created to interface between the <b>ssl</b> and <b>fd</b>. The BIO and hence the SSL engine inherit the behaviour of <b>fd</b>. If <b>fd</b> is nonblocking, the <b>ssl</b> will also have nonblocking behaviour.</p>
<p>When used on a QUIC connection SSL object, a <b>datagram BIO</b> is automatically created instead of a <b>socket BIO</b>. These functions fail if called on a QUIC stream SSL object.</p>
<p>If there was already a BIO connected to <b>ssl</b>, <b>BIO_free()</b> will be called (for both the reading and writing side, if different).</p>
<p><b>SSL_set_rfd()</b> and <b>SSL_set_wfd()</b> perform the respective action, but only for the read channel or the write channel, which can be set independently.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>0</dt> 
<dd>The operation failed. Check the error stack to find out why.</dd> 
<dt>1</dt> 
<dd>The operation succeeded.</dd>
</dl> <h2>NOTES</h2>
<p>On Windows, a socket handle is a 64-bit data type (UINT_PTR), which leads to a compiler warning (conversion from 'SOCKET' to 'int', possible loss of data) when passing the socket handle to SSL_set_*<b>fd()</b>. For the time being, this warning can safely be ignored, because although the Microsoft documentation claims that the upper limit is INVALID_SOCKET-1 (2^64 - 2), in practice the current <b>socket()</b> implementation returns an index into the kernel handle table, the size of which is limited to 2^24.</p> <h2>SEE ALSO</h2>
<p><b>SSL_get_fd</b>(3), <b>SSL_set_bio</b>(3), <b>SSL_connect</b>(3), <b>SSL_accept</b>(3), <b>SSL_shutdown</b>(3), <b>ssl</b>(7) , <b>bio</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
