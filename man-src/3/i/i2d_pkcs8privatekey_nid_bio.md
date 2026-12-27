---
title: "i2d_PKCS8PrivateKey_nid_bio(3)"
name: "i2d_pkcs8privatekey_nid_bio"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i2d_pkcs8privatekey_nid_bio/"
description: "d2i_PKCS8PrivateKey_bio, d2i_PKCS8PrivateKey_fp, i2d_PKCS8PrivateKey_bio, i2d_PKCS8PrivateKey_fp, i2d_PKCS8PrivateKey_nid_bio, i2d_PKCS8PrivateKey_nid_fp – PKCS#8 format private key functions"
---

<p>d2i_PKCS8PrivateKey_bio, d2i_PKCS8PrivateKey_fp, i2d_PKCS8PrivateKey_bio, i2d_PKCS8PrivateKey_fp, i2d_PKCS8PrivateKey_nid_bio, i2d_PKCS8PrivateKey_nid_fp – PKCS#8 format private key functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pem.h&gt;
 EVP_PKEY *d2i_PKCS8PrivateKey_bio(BIO *bp, EVP_PKEY **x, pem_password_cb *cb, void *u);
 EVP_PKEY *d2i_PKCS8PrivateKey_fp(FILE *fp, EVP_PKEY **x, pem_password_cb *cb, void *u);
 int i2d_PKCS8PrivateKey_bio(BIO *bp, const EVP_PKEY *x, const EVP_CIPHER *enc,
                             char *kstr, int klen,
                             pem_password_cb *cb, void *u);
 int i2d_PKCS8PrivateKey_fp(FILE *fp, const EVP_PKEY *x, const EVP_CIPHER *enc,
                            char *kstr, int klen,
                            pem_password_cb *cb, void *u);
 int i2d_PKCS8PrivateKey_nid_bio(BIO *bp, const EVP_PKEY *x, int nid,
                                 char *kstr, int klen,
                                 pem_password_cb *cb, void *u);
 int i2d_PKCS8PrivateKey_nid_fp(FILE *fp, const EVP_PKEY *x, int nid,
                                char *kstr, int klen,
                                pem_password_cb *cb, void *u);</code></pre><h2>DESCRIPTION</h2>
<p>The PKCS#8 functions encode and decode private keys in PKCS#8 format using both PKCS#5 v1.5 and PKCS#5 v2.0 password based encryption algorithms.</p>
<p>Other than the use of DER as opposed to PEM these functions are identical to the corresponding <b>PEM</b> function as described in <b>PEM_read_PrivateKey</b>(3).</p> <h2>NOTES</h2>
<p>These functions are currently the only way to store encrypted private keys using DER format.</p>
<p>Currently all the functions use BIOs or FILE pointers, there are no functions which support password-protection and work directly on memory: this can be readily worked around by converting the buffers to memory BIOs, see <b>BIO_s_mem</b>(3) for details. If password-protection is not required, the <b>i2d_PKCS8PrivateKey</b>(3) function encodes a private key to an unencrypted DER <b>PKCS#8</b> form.</p>
<p>These functions make no assumption regarding the pass phrase received from the password callback. It will simply be treated as a byte sequence.</p> <h2>RETURN VALUES</h2>
<p><b>d2i_PKCS8PrivateKey_bio()</b> and <b>d2i_PKCS8PrivateKey_fp()</b> return a valid <b>EVP_PKEY</b> structure or NULL if an error occurred.</p>
<p><b>i2d_PKCS8PrivateKey_bio()</b>, <b>i2d_PKCS8PrivateKey_fp()</b>, <b>i2d_PKCS8PrivateKey_nid_bio()</b> and <b>i2d_PKCS8PrivateKey_nid_fp()</b> return 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>i2d_PKCS8PrivateKey</b>(3), <b>PEM_read_PrivateKey</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p><b>i2d_PKCS8PrivateKey</b>(3) was added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
