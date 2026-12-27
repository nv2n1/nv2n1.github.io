---
title: "i2b_PVK_bio_ex(3)"
name: "i2b_pvk_bio_ex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i2b_pvk_bio_ex/"
description: "b2i_PVK_bio, b2i_PVK_bio_ex, i2b_PVK_bio, i2b_PVK_bio_ex – Decode and encode functions for reading and writing MSBLOB format private keys"
---

<p>b2i_PVK_bio, b2i_PVK_bio_ex, i2b_PVK_bio, i2b_PVK_bio_ex – Decode and encode functions for reading and writing MSBLOB format private keys</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pem.h&gt;
 EVP_PKEY *b2i_PVK_bio(BIO *in, pem_password_cb *cb, void *u);
 EVP_PKEY *b2i_PVK_bio_ex(BIO *in, pem_password_cb *cb, void *u,
                          OSSL_LIB_CTX *libctx, const char *propq);
 int i2b_PVK_bio(BIO *out, const EVP_PKEY *pk, int enclevel,
                 pem_password_cb *cb, void *u);
 int i2b_PVK_bio_ex(BIO *out, const EVP_PKEY *pk, int enclevel,
                    pem_password_cb *cb, void *u,
                    OSSL_LIB_CTX *libctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>b2i_PVK_bio_ex()</b> decodes a private key of MSBLOB format read from a <b>BIO</b>. It attempts to automatically determine the key type. If the key is encrypted then <i>cb</i> is called with the user data <i>u</i> in order to obtain a password to decrypt the key. The supplied library context <i>libctx</i> and property query string <i>propq</i> are used in any decrypt operation.</p>
<p><b>b2i_PVK_bio()</b> does the same as <b>b2i_PVK_bio_ex()</b> except that the default library context and property query string are used.</p>
<p><b>i2b_PVK_bio_ex()</b> encodes <i>pk</i> using MSBLOB format. If <i>enclevel</i> is 1 then a password obtained via <i>pem_password_cb</i> is used to encrypt the private key. If <i>enclevel</i> is 0 then no encryption is applied. The user data in <i>u</i> is passed to the password callback. The supplied library context <i>libctx</i> and property query string <i>propq</i> are used in any decrypt operation.</p>
<p><b>i2b_PVK_bio()</b> does the same as <b>i2b_PVK_bio_ex()</b> except that the default library context and property query string are used.</p> <h2>RETURN VALUES</h2>
<p>The <b>b2i_PVK_bio()</b> and <b>b2i_PVK_bio_ex()</b> functions return a valid <b>EVP_KEY</b> structure or <b>NULL</b> if an error occurs. The error code can be obtained by calling <b>ERR_get_error</b>(3).</p>
<p><b>i2b_PVK_bio()</b> and <b>i2b_PVK_bio_ex()</b> return the number of bytes successfully encoded or a negative value if an error occurs. The error code can be obtained by calling <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>d2i_PKCS8PrivateKey_bio</b>(3)</p> <h2>HISTORY</h2>
<p><b>b2i_PVK_bio_ex()</b> and <b>i2b_PVK_bio_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
