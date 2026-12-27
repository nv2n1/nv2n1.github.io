---
title: "SSL_CTX_get_max_cert_list(3)"
name: "ssl_ctx_get_max_cert_list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_get_max_cert_list/"
description: "SSL_CTX_set_max_cert_list, SSL_CTX_get_max_cert_list, SSL_set_max_cert_list, SSL_get_max_cert_list – manipulate allowed size for the peer's certificate chain"
---

<p>SSL_CTX_set_max_cert_list, SSL_CTX_get_max_cert_list, SSL_set_max_cert_list, SSL_get_max_cert_list – manipulate allowed size for the peer's certificate chain</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_set_max_cert_list(SSL_CTX *ctx, long size);
 long SSL_CTX_get_max_cert_list(SSL_CTX *ctx);
 long SSL_set_max_cert_list(SSL *ssl, long size);
 long SSL_get_max_cert_list(SSL *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_max_cert_list()</b> sets the maximum size allowed for the peer's certificate chain for all SSL objects created from <b>ctx</b> to be &lt;size&gt; bytes. The SSL objects inherit the setting valid for <b>ctx</b> at the time <b>SSL_new</b>(3) is being called.</p>
<p><b>SSL_CTX_get_max_cert_list()</b> returns the currently set maximum size for <b>ctx</b>.</p>
<p><b>SSL_set_max_cert_list()</b> sets the maximum size allowed for the peer's certificate chain for <b>ssl</b> to be &lt;size&gt; bytes. This setting stays valid until a new value is set.</p>
<p><b>SSL_get_max_cert_list()</b> returns the currently set maximum size for <b>ssl</b>.</p> <h2>NOTES</h2>
<p>During the handshake process, the peer may send a certificate chain. The TLS/SSL standard does not give any maximum size of the certificate chain. The OpenSSL library handles incoming data by a dynamically allocated buffer. In order to prevent this buffer from growing without bounds due to data received from a faulty or malicious peer, a maximum size for the certificate chain is set.</p>
<p>The default value for the maximum certificate chain size is 100kB (30kB on the 16-bit DOS platform). This should be sufficient for usual certificate chains (OpenSSL's default maximum chain length is 10, see <b>SSL_CTX_set_verify</b>(3), and certificates without special extensions have a typical size of 1-2kB).</p>
<p>For special applications it can be necessary to extend the maximum certificate chain size allowed to be sent by the peer, see e.g. the work on &quot;Internet X.509 Public Key Infrastructure Proxy Certificate Profile&quot; and &quot;TLS Delegation Protocol&quot; at http://www.ietf.org/ and http://www.globus.org/ .</p>
<p>Under normal conditions it should never be necessary to set a value smaller than the default, as the buffer is handled dynamically and only uses the memory actually required by the data sent by the peer.</p>
<p>If the maximum certificate chain size allowed is exceeded, the handshake will fail with an SSL_R_EXCESSIVE_MESSAGE_SIZE error.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_max_cert_list()</b> and <b>SSL_set_max_cert_list()</b> return the previously set value.</p>
<p><b>SSL_CTX_get_max_cert_list()</b> and <b>SSL_get_max_cert_list()</b> return the currently set value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_new</b>(3), <b>SSL_CTX_set_verify</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
