---
title: "PKCS12_item_decrypt_d2i_ex(3)"
name: "pkcs12_item_decrypt_d2i_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_item_decrypt_d2i_ex/"
description: "PKCS12_item_decrypt_d2i, PKCS12_item_decrypt_d2i_ex, PKCS12_item_i2d_encrypt, PKCS12_item_i2d_encrypt_ex – PKCS12 item encrypt/decrypt functions"
---

<p>PKCS12_item_decrypt_d2i, PKCS12_item_decrypt_d2i_ex, PKCS12_item_i2d_encrypt, PKCS12_item_i2d_encrypt_ex – PKCS12 item encrypt/decrypt functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 void *PKCS12_item_decrypt_d2i(const X509_ALGOR *algor, const ASN1_ITEM *it,
                               const char *pass, int passlen,
                               const ASN1_OCTET_STRING *oct, int zbuf);
 void *PKCS12_item_decrypt_d2i_ex(const X509_ALGOR *algor, const ASN1_ITEM *it,
                                  const char *pass, int passlen,
                                  const ASN1_OCTET_STRING *oct, int zbuf,
                                  OSSL_LIB_CTX *libctx,
                                  const char *propq);
 ASN1_OCTET_STRING *PKCS12_item_i2d_encrypt(X509_ALGOR *algor,
                                            const ASN1_ITEM *it,
                                            const char *pass, int passlen,
                                            void *obj, int zbuf);
 ASN1_OCTET_STRING *PKCS12_item_i2d_encrypt_ex(X509_ALGOR *algor,
                                               const ASN1_ITEM *it,
                                               const char *pass, int passlen,
                                               void *obj, int zbuf,
                                               OSSL_LIB_CTX *ctx,
                                               const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_item_decrypt_d2i()</b> and <b>PKCS12_item_decrypt_d2i_ex()</b> decrypt an octet string containing an ASN.1 encoded object using the algorithm <i>algor</i> and password <i>pass</i> of length <i>passlen</i>. If <i>zbuf</i> is nonzero then the output buffer will zeroed after the decrypt.</p>
<p><b>PKCS12_item_i2d_encrypt()</b> and <b>PKCS12_item_i2d_encrypt_ex()</b> encrypt an ASN.1 object <i>it</i> using the algorithm <i>algor</i> and password <i>pass</i> of length <i>passlen</i>, returning an encoded object in <i>obj</i>. If <i>zbuf</i> is nonzero then the buffer containing the input encoding will be zeroed after the encrypt.</p>
<p>Functions ending in <b>_ex()</b> allow for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_item_decrypt_d2i()</b> and <b>PKCS12_item_decrypt_d2i_ex()</b> return the decrypted object or NULL if an error occurred.</p>
<p><b>PKCS12_item_i2d_encrypt()</b> and <b>PKCS12_item_i2d_encrypt_ex()</b> return the encrypted data as an ASN.1 Octet String or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_pbe_crypt_ex</b>(3), <b>PKCS8_encrypt_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>PKCS12_item_decrypt_d2i_ex()</b> and <b>PKCS12_item_i2d_encrypt_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
