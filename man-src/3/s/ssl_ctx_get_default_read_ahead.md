---
title: "SSL_CTX_get_default_read_ahead(3)"
name: "ssl_ctx_get_default_read_ahead"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_default_read_ahead/"
description: "SSL_CTX_set_read_ahead, SSL_CTX_get_read_ahead, SSL_set_read_ahead, SSL_get_read_ahead, SSL_CTX_get_default_read_ahead – manage whether to read as many input bytes as possible"
---

<p>SSL_CTX_set_read_ahead, SSL_CTX_get_read_ahead, SSL_set_read_ahead, SSL_get_read_ahead, SSL_CTX_get_default_read_ahead – manage whether to read as many input bytes as possible</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_set_read_ahead(SSL *s, int yes);
 int SSL_get_read_ahead(const SSL *s);
 SSL_CTX_set_read_ahead(SSL_CTX *ctx, int yes);
 long SSL_CTX_get_read_ahead(SSL_CTX *ctx);
 long SSL_CTX_get_default_read_ahead(SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_read_ahead()</b> and <b>SSL_set_read_ahead()</b> set whether we should read as many input bytes as possible (for nonblocking reads) or not. For example if <b>x</b> bytes are currently required by OpenSSL, but <b>y</b> bytes are available from the underlying BIO (where <b>y</b> &gt; <b>x</b>), then OpenSSL will read all <b>y</b> bytes into its buffer (providing that the buffer is large enough) if reading ahead is on, or <b>x</b> bytes otherwise. Setting the parameter <b>yes</b> to 0 turns reading ahead is off, other values turn it on. <b>SSL_CTX_set_default_read_ahead()</b> is identical to <b>SSL_CTX_set_read_ahead()</b>.</p>
<p><b>SSL_CTX_get_read_ahead()</b> and <b>SSL_get_read_ahead()</b> indicate whether reading ahead has been set or not. <b>SSL_CTX_get_default_read_ahead()</b> is identical to <b>SSL_CTX_get_read_ahead()</b>.</p>
<p>These functions cannot be used with QUIC SSL objects. <b>SSL_set_read_ahead()</b> has no effect if called on a QUIC SSL object.</p> <h2>NOTES</h2>
<p>These functions have no impact when used with DTLS. The return values for <b>SSL_CTX_get_read_head()</b> and <b>SSL_get_read_ahead()</b> are undefined for DTLS. Setting <b>read_ahead</b> can impact the behaviour of the <b>SSL_pending()</b> function (see <b>SSL_pending</b>(3)).</p>
<p>Since <b>SSL_read()</b> can return <b>SSL_ERROR_WANT_READ</b> for non-application data records, and <b>SSL_has_pending()</b> can't tell the difference between processed and unprocessed data, it's recommended that if read ahead is turned on that <b>SSL_MODE_AUTO_RETRY</b> is not turned off using <b>SSL_CTX_clear_mode()</b>. That will prevent getting <b>SSL_ERROR_WANT_READ</b> when there is still a complete record available that hasn't been processed.</p>
<p>If the application wants to continue to use the underlying transport (e.g. TCP connection) after the SSL connection is finished using <b>SSL_shutdown()</b> reading ahead should be turned off. Otherwise the SSL structure might read data that it shouldn't.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_read_ahead()</b> and <b>SSL_CTX_get_read_ahead()</b> return 0 if reading ahead is off, and non zero otherwise.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_pending</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
