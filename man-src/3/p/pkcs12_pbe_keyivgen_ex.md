---
title: "PKCS12_PBE_keyivgen_ex(3)"
name: "pkcs12_pbe_keyivgen_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_pbe_keyivgen_ex/"
description: "PKCS12_PBE_keyivgen, PKCS12_PBE_keyivgen_ex, PKCS12_pbe_crypt, PKCS12_pbe_crypt_ex – PKCS#12 Password based encryption"
---

<p>PKCS12_PBE_keyivgen, PKCS12_PBE_keyivgen_ex, PKCS12_pbe_crypt, PKCS12_pbe_crypt_ex – PKCS#12 Password based encryption</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int PKCS12_PBE_keyivgen(EVP_CIPHER_CTX *ctx, const char *pass, int passlen,
                         ASN1_TYPE *param, const EVP_CIPHER *cipher,
                         const EVP_MD *md_type, int en_de);
 int PKCS12_PBE_keyivgen_ex(EVP_CIPHER_CTX *ctx, const char *pass, int passlen,
                            ASN1_TYPE *param, const EVP_CIPHER *cipher,
                            const EVP_MD *md_type, int en_de,
                            OSSL_LIB_CTX *libctx, const char *propq);
 unsigned char *PKCS12_pbe_crypt(const X509_ALGOR *algor,
                                 const char *pass, int passlen,
                                 const unsigned char *in, int inlen,
                                 unsigned char **data, int *datalen,
                                 int en_de);
 unsigned char *PKCS12_pbe_crypt_ex(const X509_ALGOR *algor,
                                    const char *pass, int passlen,
                                    const unsigned char *in, int inlen,
                                    unsigned char **data, int *datalen,
                                    int en_de, OSSL_LIB_CTX *libctx,
                                    const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_PBE_keyivgen()</b> and <b>PKCS12_PBE_keyivgen_ex()</b> take a password <i>pass</i> of length <i>passlen</i>, parameters <i>param</i> and a message digest function <i>md_type</i> and perform a key derivation according to PKCS#12. The resulting key is then used to initialise the cipher context <i>ctx</i> with a cipher <i>cipher</i> for encryption (<i>en_de</i>=1) or decryption (<i>en_de</i>=0).</p>
<p><b>PKCS12_PBE_keyivgen_ex()</b> also allows the application to specify a library context <i>libctx</i> and property query <i>propq</i> to select appropriate algorithm implementations.</p>
<p><b>PKCS12_pbe_crypt()</b> and <b>PKCS12_pbe_crypt_ex()</b> will encrypt or decrypt a buffer based on the algorithm in <i>algor</i> and password <i>pass</i> of length <i>passlen</i>. The input is from <i>in</i> of length <i>inlen</i> and output is into a malloc'd buffer returned in <i>*data</i> of length <i>datalen</i>. The operation is determined by <i>en_de</i>, encryption (<i>en_de</i>=1) or decryption (<i>en_de</i>=0).</p>
<p><b>PKCS12_pbe_crypt_ex()</b> allows the application to specify a library context <i>libctx</i> and property query <i>propq</i> to select appropriate algorithm implementations.</p>
<p><i>pass</i> is the password used in the derivation of length <i>passlen</i>. <i>pass</i> is an optional parameter and can be NULL. If <i>passlen</i> is -1, then the function will calculate the length of <i>pass</i> using <b>strlen()</b>.</p>
<p><i>salt</i> is the salt used in the derivation of length <i>saltlen</i>. If the <i>salt</i> is NULL, then <i>saltlen</i> must be 0. The function will not attempt to calculate the length of the <i>salt</i> because it is not assumed to be NULL terminated.</p>
<p><i>iter</i> is the iteration count and its value should be greater than or equal to 1. RFC 2898 suggests an iteration count of at least 1000. Any <i>iter</i> less than 1 is treated as a single iteration.</p>
<p><i>digest</i> is the message digest function used in the derivation.</p>
<p>Functions ending in <b>_ex()</b> take optional parameters <i>libctx</i> and <i>propq</i> which are used to select appropriate algorithm implementations.</p> <h2>NOTES</h2>
<p>The functions are typically used in PKCS#12 to encrypt objects.</p>
<p>These functions make no assumption regarding the given password. It will simply be treated as a byte sequence.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_PBE_keyivgen()</b>, <b>PKCS12_PBE_keyivgen_ex()</b> return 1 on success or 0 on error.</p>
<p><b>PKCS12_pbe_crypt()</b> and <b>PKCS12_pbe_crypt_ex()</b> return a buffer containing the output or NULL if an error occurred.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 7292 (&lt;https://tools.ietf.org/html/rfc7292&gt;)</p> <h2>SEE ALSO</h2>
<p><b>EVP_PBE_CipherInit_ex</b>(3), <b>PKCS8_encrypt_ex</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p><b>PKCS12_PBE_keyivgen_ex()</b> and <b>PKCS12_pbe_crypt_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
