---
title: "SSL_CTX_set_ssl_version(3)"
name: "ssl_ctx_set_ssl_version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_ssl_version/"
description: "SSL_CTX_set_ssl_version, SSL_CTX_get_ssl_method, SSL_set_ssl_method, SSL_get_ssl_method – choose a new TLS/SSL method"
---

<p>SSL_CTX_set_ssl_version, SSL_CTX_get_ssl_method, SSL_set_ssl_method, SSL_get_ssl_method – choose a new TLS/SSL method</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set_ssl_version(SSL_CTX *ctx, const SSL_METHOD *method);
 const SSL_METHOD *SSL_CTX_get_ssl_method(const SSL_CTX *ctx);
 int SSL_set_ssl_method(SSL *s, const SSL_METHOD *method);
 const SSL_METHOD *SSL_get_ssl_method(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_ssl_version()</b> sets a new default TLS/SSL <b>method</b> for SSL objects newly created from this <b>ctx</b>. Most of the configuration attached to the SSL_CTX object is retained, with the exception of the configured TLS ciphers, which are reset to the default values. SSL objects already created from this SSL_CTX with <b>SSL_new</b>(3) are not affected, except when <b>SSL_clear</b>(3) is being called, as described below.</p>
<p><b>SSL_CTX_get_ssl_method()</b> returns the SSL_METHOD which was used to construct the SSL_CTX.</p>
<p><b>SSL_set_ssl_method()</b> sets a new TLS/SSL <b>method</b> for a particular <b>ssl</b> object. It may be reset, when <b>SSL_clear()</b> is called.</p>
<p><b>SSL_get_ssl_method()</b> returns a pointer to the TLS/SSL method set in <b>ssl</b>.</p> <h2>NOTES</h2>
<p>The available <b>method</b> choices are described in <b>SSL_CTX_new</b>(3).</p>
<p>When <b>SSL_clear</b>(3) is called and no session is connected to an SSL object, the method of the SSL object is reset to the method currently set in the corresponding SSL_CTX object.</p>
<p><b>SSL_CTX_set_version()</b> has unusual semantics and no clear use case; it would usually be preferable to create a new SSL_CTX object than to try to reuse an existing one in this fashion. Its usage is considered deprecated.</p>
<p><b>SSL_set_ssl_method()</b> cannot be used to change a non-QUIC SSL object to a QUIC SSL object or vice versa, or change a QUIC SSL object from one QUIC method to another.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur for <b>SSL_CTX_set_ssl_version()</b> and <b>SSL_set_ssl_method()</b>:</p>
<dl> 
<dt>0</dt> 
<dd>The new choice failed, check the error stack to find out the reason.</dd> 
<dt>1</dt> 
<dd>The operation succeeded.</dd>
</dl>
<p><b>SSL_CTX_get_ssl_method()</b> and <b>SSL_get_ssl_method()</b> always return non-NULL pointers.</p> <h2>SEE ALSO</h2>
<p><b>SSL_CTX_new</b>(3), <b>SSL_new</b>(3), <b>SSL_clear</b>(3), <b>ssl</b>(7), <b>SSL_set_connect_state</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_CTX_set_ssl_version()</b> was deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
