---
title: "PEM_X509_INFO_read_bio_ex(3)"
name: "pem_x509_info_read_bio_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pem_x509_info_read_bio_ex/"
description: "PEM_X509_INFO_read_ex, PEM_X509_INFO_read, PEM_X509_INFO_read_bio_ex, PEM_X509_INFO_read_bio – read PEM-encoded data structures into one or more X509_INFO objects"
---

<p>PEM_X509_INFO_read_ex, PEM_X509_INFO_read, PEM_X509_INFO_read_bio_ex, PEM_X509_INFO_read_bio – read PEM-encoded data structures into one or more X509_INFO objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pem.h&gt;
 STACK_OF(X509_INFO) *PEM_X509_INFO_read_ex(FILE *fp, STACK_OF(X509_INFO) *sk,
                                            pem_password_cb *cb, void *u,
                                            OSSL_LIB_CTX *libctx,
                                            const char *propq);
 STACK_OF(X509_INFO) *PEM_X509_INFO_read(FILE *fp, STACK_OF(X509_INFO) *sk,
                                         pem_password_cb *cb, void *u);
 STACK_OF(X509_INFO) *PEM_X509_INFO_read_bio_ex(BIO *bio,
                                                STACK_OF(X509_INFO) *sk,
                                                pem_password_cb *cb, void *u,
                                                OSSL_LIB_CTX *libctx,
                                                const char *propq);
 STACK_OF(X509_INFO) *PEM_X509_INFO_read_bio(BIO *bp, STACK_OF(X509_INFO) *sk,
                                             pem_password_cb *cb, void *u);</code></pre><h2>DESCRIPTION</h2>
<p><b>PEM_X509_INFO_read_ex()</b> loads the <b>X509_INFO</b> objects from a file <i>fp</i>.</p>
<p><b>PEM_X509_INFO_read()</b> is similar to <b>PEM_X509_INFO_read_ex()</b> but uses the default (NULL) library context <i>libctx</i> and empty property query <i>propq</i>.</p>
<p><b>PEM_X509_INFO_read_bio_ex()</b> loads the <b>X509_INFO</b> objects using a bio <i>bp</i>.</p>
<p><b>PEM_X509_INFO_read_bio()</b> is similar to <b>PEM_X509_INFO_read_bio_ex()</b> but uses the default (NULL) library context <i>libctx</i> and empty property query <i>propq</i>.</p>
<p>Each of the loaded <b>X509_INFO</b> objects can contain a CRL, a certificate, and/or a private key. The elements are read sequentially, and as far as they are of different type than the elements read before, they are combined into the same <b>X509_INFO</b> object. The idea behind this is that if, for instance, a certificate is followed by a private key, the private key is supposed to correspond to the certificate.</p>
<p>If the input stack <i>sk</i> is NULL a new stack is allocated, else the given stack is extended.</p>
<p>The optional <i>cb</i> and <i>u</i> parameters can be used for providing a pass phrase needed for decrypting encrypted PEM structures (normally only private keys). See <b>PEM_read_bio_PrivateKey</b>(3) and <b>passphrase-encoding</b>(7) for details.</p>
<p>The library context <i>libctx</i> and property query <i>propq</i> are used for fetching algorithms from providers.</p> <h2>RETURN VALUES</h2>
<p><b>PEM_X509_INFO_read_ex()</b>, <b>PEM_X509_INFO_read()</b>, <b>PEM_X509_INFO_read_bio_ex()</b> and <b>PEM_X509_INFO_read_bio()</b> return a stack of <b>X509_INFO</b> objects or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>PEM_read_bio_ex</b>(3), <b>PEM_read_bio_PrivateKey</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p>The functions <b>PEM_X509_INFO_read_ex()</b> and <b>PEM_X509_INFO_read_bio_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
