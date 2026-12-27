---
title: "SSL_get0_connection(3)"
name: "ssl_get0_connection"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get0_connection/"
description: "SSL_get0_connection, SSL_is_connection – get a QUIC connection SSL object from a QUIC stream SSL object"
---

<p>SSL_get0_connection, SSL_is_connection – get a QUIC connection SSL object from a QUIC stream SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL *SSL_get0_connection(SSL *ssl);
 int SSL_is_connection(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SSL_get0_connection()</b> function, when called on a QUIC stream SSL object, returns the QUIC connection SSL object which the QUIC stream SSL object belongs to.</p>
<p>When called on a QUIC connection SSL object, it returns the same object.</p>
<p>When called on a non-QUIC object, it returns the same object it was passed.</p>
<p><b>SSL_is_connection()</b> returns 1 for QUIC connection SSL objects and for non-QUIC SSL objects, but returns 0 for QUIC stream SSL objects.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get0_connection()</b> returns the QUIC connection SSL object (for a QUIC stream SSL object) and otherwise returns the same SSL object passed. It always returns non-NULL.</p>
<p><b>SSL_is_connection()</b> returns 1 if the SSL object is not a QUIC stream SSL object and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>SSL_new</b>(3), <b>SSL_new_stream</b>(3), <b>SSL_accept_stream</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
