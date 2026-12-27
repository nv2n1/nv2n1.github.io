---
title: "SSL_CTX_set_purpose(3)"
name: "ssl_ctx_set_purpose"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_purpose/"
description: "SSL_CTX_get0_param, SSL_get0_param, SSL_CTX_set1_param, SSL_set1_param, SSL_CTX_set_purpose, SSL_CTX_set_trust, SSL_set_purpose, SSL_set_trust – get and set verification parameters"
---

<p>SSL_CTX_get0_param, SSL_get0_param, SSL_CTX_set1_param, SSL_set1_param, SSL_CTX_set_purpose, SSL_CTX_set_trust, SSL_set_purpose, SSL_set_trust – get and set verification parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 X509_VERIFY_PARAM *SSL_CTX_get0_param(SSL_CTX *ctx);
 X509_VERIFY_PARAM *SSL_get0_param(SSL *ssl);
 int SSL_CTX_set1_param(SSL_CTX *ctx, X509_VERIFY_PARAM *vpm);
 int SSL_set1_param(SSL *ssl, X509_VERIFY_PARAM *vpm);
 int SSL_CTX_set_purpose(SSL_CTX *ctx, int purpose);
 int SSL_set_purpose(SSL *ssl, int purpose);
 int SSL_CTX_set_trust(SSL_CTX *ctx, int trust);
 int SSL_set_trust(SSL *ssl, int trust);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_get0_param()</b> and <b>SSL_get0_param()</b> retrieve an internal pointer to the verification parameters for <b>ctx</b> or <b>ssl</b> respectively. The returned pointer must not be freed by the calling application.</p>
<p><b>SSL_CTX_set1_param()</b> and <b>SSL_set1_param()</b> set the verification parameters to <b>vpm</b> for <b>ctx</b> or <b>ssl</b>.</p>
<p>The functions <b>SSL_CTX_set_purpose()</b> and <b>SSL_set_purpose()</b> are shorthands which set the purpose parameter on the verification parameters object. These functions are equivalent to calling <b>X509_VERIFY_PARAM_set_purpose()</b> directly.</p>
<p>The functions <b>SSL_CTX_set_trust()</b> and <b>SSL_set_trust()</b> are similarly shorthands which set the trust parameter on the verification parameters object. These functions are equivalent to calling <b>X509_VERIFY_PARAM_set_trust()</b> directly.</p> <h2>NOTES</h2>
<p>Typically parameters are retrieved from an <b>SSL_CTX</b> or <b>SSL</b> structure using <b>SSL_CTX_get0_param()</b> or <b>SSL_get0_param()</b> and an application modifies them to suit its needs: for example to add a hostname check.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_get0_param()</b> and <b>SSL_get0_param()</b> return a pointer to an <b>X509_VERIFY_PARAM</b> structure.</p>
<p><b>SSL_CTX_set1_param()</b>, <b>SSL_set1_param()</b>, <b>SSL_CTX_set_purpose()</b>, <b>SSL_set_purpose()</b>, <b>SSL_CTX_set_trust()</b> and <b>SSL_set_trust()</b> return 1 for success and 0 for failure.</p> <h2>EXAMPLES</h2>
<p>Check hostname matches &quot;www.foo.com&quot; in peer certificate:</p>

<pre> X509_VERIFY_PARAM *vpm = SSL_get0_param(ssl);
 X509_VERIFY_PARAM_set1_host(vpm, &quot;www.foo.com&quot;, 0);
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>X509_VERIFY_PARAM_set_flags</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
