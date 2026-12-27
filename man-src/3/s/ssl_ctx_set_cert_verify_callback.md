---
title: "SSL_CTX_set_cert_verify_callback(3)"
name: "ssl_ctx_set_cert_verify_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_cert_verify_callback/"
description: "SSL_CTX_set_cert_verify_callback – set peer certificate verification procedure"
---

<p>SSL_CTX_set_cert_verify_callback – set peer certificate verification procedure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_cert_verify_callback(SSL_CTX *ctx,
                                       int (*callback)(X509_STORE_CTX *, void *),
                                       void *arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_cert_verify_callback()</b> sets the verification callback function for <i>ctx</i>. SSL objects that are created from <i>ctx</i> inherit the setting valid at the time when <b>SSL_new</b>(3) is called.</p> <h2>NOTES</h2>
<p>When a peer certificate has been received during an SSL/TLS handshake, a verification function is called regardless of the verification mode. If the application does not explicitly specify a verification callback function, the built-in verification function is used. If a verification callback <i>callback</i> is specified via <b>SSL_CTX_set_cert_verify_callback()</b>, the supplied callback function is called instead with the arguments callback(X509_STORE_CTX *x509_store_ctx, void *arg). The argument <i>arg</i> is specified by the application when setting <i>callback</i>. By setting <i>callback</i> to NULL, the default behaviour is restored.</p>
<p><i>callback</i> should return 1 to indicate verification success and 0 to indicate verification failure. In server mode, a return value of 0 leads to handshake failure. In client mode, the behaviour is as follows. All values, including 0, are ignored if the verification mode is <b>SSL_VERIFY_NONE</b>. Otherwise, when the return value is less than or equal to 0, the handshake will fail.</p>
<p>In client mode <i>callback</i> may also call the <b>SSL_set_retry_verify</b>(3) function on the <b>SSL</b> object set in the <i>x509_store_ctx</i> ex data (see <b>SSL_get_ex_data_X509_STORE_CTX_idx</b>(3)) and return 1. This would be typically done in case the certificate verification was not yet able to succeed. This makes the handshake suspend and return control to the calling application with <b>SSL_ERROR_WANT_RETRY_VERIFY</b>. The app can for instance fetch further certificates or cert status information needed for the verification. Calling <b>SSL_connect</b>(3) again resumes the connection attempt by retrying the server certificate verification step. This process may even be repeated if need be.</p>
<p>In any case a viable verification result value must be reflected in the <b>error</b> member of <i>x509_store_ctx</i>, which can be done using <b>X509_STORE_CTX_set_error</b>(3). This is particularly important in case the <i>callback</i> allows the connection to continue (by returning 1). Note that the verification status in the store context is a possibly durable indication of the chain's validity! This gets recorded in the SSL session (and thus also in session tickets) and the validity of the originally presented chain is then visible on resumption, even though no chain is presented int that case. Moreover, the calling application will be informed about the detailed result of the verification procedure and may elect to base further decisions on it.</p>
<p><i>callback</i> may call <b>X509_verify_cert</b>(3) to run the built-in verification function. This may be useful if application wishes to dynamically reconfigure <i>x509_store_ctx</i> before verification, or postprocess the result. In this case, <b>X509_verify_cert</b>(3) will set the <b>error</b> member as described above.</p>
<p>Within <i>x509_store_ctx</i>, <i>callback</i> has access to the <i>verify_callback</i> function set using <b>SSL_CTX_set_verify</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_cert_verify_callback()</b> does not return a value.</p> <h2>WARNINGS</h2>
<p>Do not mix the verification callback described in this function with the <b>verify_callback</b> function called during the verification process. The latter is set using the <b>SSL_CTX_set_verify</b>(3) family of functions.</p>
<p>Providing a complete verification procedure including certificate purpose settings etc is a complex task. The built-in procedure is quite powerful and in most cases it should be sufficient to modify its behaviour using the <b>verify_callback</b> function.</p> <h2>BUGS</h2>
<p><b>SSL_CTX_set_cert_verify_callback()</b> does not provide diagnostic information.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_verify</b>(3), <b>X509_STORE_CTX_set_error</b>(3), <b>SSL_get_verify_result</b>(3), <b>SSL_set_retry_verify</b>(3), <b>SSL_CTX_load_verify_locations</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
