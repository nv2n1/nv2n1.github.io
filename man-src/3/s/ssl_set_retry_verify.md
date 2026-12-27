---
title: "SSL_set_retry_verify(3)"
name: "ssl_set_retry_verify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set_retry_verify/"
description: "SSL_set_retry_verify – indicate that certificate verification should be retried"
---

<p>SSL_set_retry_verify – indicate that certificate verification should be retried</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_set_retry_verify(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_retry_verify()</b> should be called from the certificate verification callback on a client when the application wants to indicate that the handshake should be suspended and the control should be returned to the application. <b>SSL_want_retry_verify</b>(3) will return 1 as a consequence until the handshake is resumed again by the application, retrying the verification step.</p>
<p>Please refer to <b>SSL_CTX_set_cert_verify_callback</b>(3) for further details.</p> <h2>NOTES</h2>
<p>The effect of calling <b>SSL_set_retry_verify()</b> outside of the certificate verification callback on the client side is undefined.</p> <h2>RETURN VALUES</h2>
<p>SSL_set_retry <b>verify()</b> returns 1 on success, 0 otherwise.</p> <h2>EXAMPLES</h2>
<p>The following code snippet shows how to obtain the <b>SSL</b> object associated with the <b>X509_STORE_CTX</b> to call the <b>SSL_set_retry_verify()</b> function:</p>

<pre>    int idx = SSL_get_ex_data_X509_STORE_CTX_idx();
    SSL *ssl;
    /* this should not happen but check anyway */
    if (idx &lt; 0
        || (ssl = X509_STORE_CTX_get_ex_data(ctx, idx)) == NULL)
        return 0;
    if (/* we need to retry verification callback */)
        return SSL_set_retry_verify(ssl);
    /* do normal processing of the verification callback */
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_connect</b>(3), <b>SSL_CTX_set_cert_verify_callback</b>(3), <b>SSL_want_retry_verify</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_set_retry_verify()</b> was added in OpenSSL 3.0.2 to replace backwards incompatible handling of a negative return value from the verification callback.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
