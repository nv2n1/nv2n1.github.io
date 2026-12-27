---
title: "SSL_set_blocking_mode(3)"
name: "ssl_set_blocking_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_blocking_mode/"
description: "SSL_set_blocking_mode, SSL_get_blocking_mode – configure blocking mode for a QUIC SSL object"
---

<p>SSL_set_blocking_mode, SSL_get_blocking_mode – configure blocking mode for a QUIC SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_set_blocking_mode(SSL *s, int blocking);
 int SSL_get_blocking_mode(SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_blocking_mode()</b> can be used to enable or disable blocking mode on a QUIC connection SSL object. By default, blocking is enabled, unless the SSL object is configured to use an underlying read or write BIO which cannot provide a poll descriptor (see <b>BIO_get_rpoll_descriptor</b>(3)), as blocking mode cannot be supported in this case.</p>
<p>To enable blocking mode, call <b>SSL_set_blocking_mode()</b> with <i>blocking</i> set to 1; to disable it, call <b>SSL_set_blocking_mode()</b> with <i>blocking</i> set to 0.</p>
<p>To retrieve the current blocking mode, call <b>SSL_get_blocking_mode()</b>.</p>
<p>Blocking mode means that calls such as <b>SSL_read()</b> and <b>SSL_write()</b> will block until the requested operation can be performed. In nonblocking mode, these calls will fail if the requested operation cannot be performed immediately; see <b>SSL_get_error</b>(3).</p>
<p>These functions are only applicable to QUIC connection SSL objects. Other kinds of SSL object, such as those for TLS, automatically function in blocking or nonblocking mode based on whether the underlying network read and write BIOs provided to the SSL object are themselves configured in nonblocking mode.</p>
<p>Where a QUIC connection SSL object is used in nonblocking mode, an application is responsible for ensuring that the SSL object is ticked regularly; see <b>SSL_handle_events</b>(3).</p>
<p>Blocking mode is disabled automatically if the application provides a QUIC connection SSL object with a network BIO which cannot support blocking mode. To re-enable blocking mode in this case, an application must set a network BIO which can support blocking mode and explicitly call <b>SSL_set_blocking_mode()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_blocking_mode()</b> returns 1 on success and 0 on failure. The function fails if called on an SSL object which does not represent a QUIC connection, or if blocking mode cannot be used for the given connection.</p>
<p><b>SSL_get_blocking_mode()</b> returns 1 if blocking is currently enabled. It returns -1 if called on an unsupported SSL object.</p> <h2>SEE ALSO</h2>
<p><b>SSL_handle_events</b>(3), <b>SSL_poll</b>(3), <b>openssl-quic</b>(7), <b>openssl-quic-concurrency</b>(7), <b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_set_blocking_mode()</b> and <b>SSL_get_blocking_mode()</b> functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
