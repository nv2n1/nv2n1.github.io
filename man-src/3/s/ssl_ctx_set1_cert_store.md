---
title: "SSL_CTX_set1_cert_store(3)"
name: "ssl_ctx_set1_cert_store"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set1_cert_store/"
description: "SSL_CTX_set_cert_store, SSL_CTX_set1_cert_store, SSL_CTX_get_cert_store – manipulate X509 certificate verification storage"
---

<p>SSL_CTX_set_cert_store, SSL_CTX_set1_cert_store, SSL_CTX_get_cert_store – manipulate X509 certificate verification storage</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_cert_store(SSL_CTX *ctx, X509_STORE *store);
 void SSL_CTX_set1_cert_store(SSL_CTX *ctx, X509_STORE *store);
 X509_STORE *SSL_CTX_get_cert_store(const SSL_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_cert_store()</b> sets/replaces the certificate verification storage of <b>ctx</b> to/with <b>store</b>. If another X509_STORE object is currently set in <b>ctx</b>, it will be <b>X509_STORE_free()</b>ed. <b>SSL_CTX_set_cert_store()</b> will take ownership of the <b>store</b>, i.e., the call X509_STORE_free(store) is no longer needed.</p>
<p><b>SSL_CTX_set1_cert_store()</b> sets/replaces the certificate verification storage of <b>ctx</b> to/with <b>store</b>. The <b>store</b>'s reference count is incremented. If another X509_STORE object is currently set in <b>ctx</b>, it will be <b>X509_STORE_free()</b>ed.</p>
<p><b>SSL_CTX_get_cert_store()</b> returns a pointer to the current certificate verification storage. <b>ctx</b> <b>MUST NOT</b> be NULL.</p> <h2>NOTES</h2>
<p>In order to verify the certificates presented by the peer, trusted CA certificates must be accessed. These CA certificates are made available via lookup methods, handled inside the X509_STORE. From the X509_STORE the X509_STORE_CTX used when verifying certificates is created.</p>
<p>Typically the trusted certificate store is handled indirectly via using <b>SSL_CTX_load_verify_locations</b>(3). Using the <b>SSL_CTX_set_cert_store()</b> and <b>SSL_CTX_get_cert_store()</b> functions it is possible to manipulate the X509_STORE object beyond the <b>SSL_CTX_load_verify_locations</b>(3) call.</p>
<p>Currently no detailed documentation on how to use the X509_STORE object is available. Not all members of the X509_STORE are used when the verification takes place. So will e.g. the <b>verify_callback()</b> be overridden with the <b>verify_callback()</b> set via the <b>SSL_CTX_set_verify</b>(3) family of functions. This document must therefore be updated when documentation about the X509_STORE object and its handling becomes available.</p>
<p><b>SSL_CTX_set_cert_store()</b> does not increment the <b>store</b>'s reference count, so it should not be used to assign an X509_STORE that is owned by another SSL_CTX.</p>
<p>To share X509_STOREs between two SSL_CTXs, use <b>SSL_CTX_get_cert_store()</b> to get the X509_STORE from the first SSL_CTX, and then use <b>SSL_CTX_set1_cert_store()</b> to assign to the second SSL_CTX and increment the reference count of the X509_STORE.</p> <h2>RESTRICTIONS</h2>
<p>The X509_STORE structure used by an SSL_CTX is used for verifying peer certificates and building certificate chains, it is also shared by every child SSL structure. Applications wanting finer control can use functions such as <b>SSL_CTX_set1_verify_cert_store()</b> instead.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_cert_store()</b> does not return diagnostic output.</p>
<p><b>SSL_CTX_set1_cert_store()</b> does not return diagnostic output.</p>
<p><b>SSL_CTX_get_cert_store()</b> returns the current setting.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_load_verify_locations</b>(3), <b>SSL_CTX_set_verify</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
