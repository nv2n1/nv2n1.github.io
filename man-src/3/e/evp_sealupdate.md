---
title: "EVP_SealUpdate(3)"
name: "evp_sealupdate"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_sealupdate/"
description: "EVP_SealInit, EVP_SealUpdate, EVP_SealFinal – EVP envelope encryption"
---

<p>EVP_SealInit, EVP_SealUpdate, EVP_SealFinal – EVP envelope encryption</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_SealInit(EVP_CIPHER_CTX *ctx, const EVP_CIPHER *type,
                  unsigned char **ek, int *ekl, unsigned char *iv,
                  EVP_PKEY **pubk, int npubk);
 int EVP_SealUpdate(EVP_CIPHER_CTX *ctx, unsigned char *out,
                    int *outl, unsigned char *in, int inl);
 int EVP_SealFinal(EVP_CIPHER_CTX *ctx, unsigned char *out, int *outl);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP envelope routines are a high-level interface to envelope encryption. They generate a random key and IV (if required) then &quot;envelope&quot; it by using public key encryption. Data can then be encrypted using this key.</p>
<p><b>EVP_SealInit()</b> initializes a cipher context <b>ctx</b> for encryption with cipher <b>type</b> using a random secret key and IV. <b>type</b> is normally supplied by a function such as <b>EVP_aes_256_cbc()</b>. The secret key is encrypted using one or more public keys, this allows the same encrypted data to be decrypted using any of the corresponding private keys. <b>ek</b> is an array of buffers where the public key encrypted secret key will be written, each buffer must contain enough room for the corresponding encrypted key: that is <b>ek[i]</b> must have room for <b>EVP_PKEY_get_size(pubk[i])</b> bytes. The actual size of each encrypted secret key is written to the array <b>ekl</b>. <b>pubk</b> is an array of <b>npubk</b> public keys.</p>
<p>The <b>iv</b> parameter is a buffer where the generated IV is written to. It must contain enough room for the corresponding cipher's IV, as determined by (for example) EVP_CIPHER_get_iv_length(type).</p>
<p>If the cipher does not require an IV then the <b>iv</b> parameter is ignored and can be <b>NULL</b>.</p>
<p><b>EVP_SealUpdate()</b> and <b>EVP_SealFinal()</b> have exactly the same properties as the <b>EVP_EncryptUpdate()</b> and <b>EVP_EncryptFinal()</b> routines, as documented on the <b>EVP_EncryptInit</b>(3) manual page.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_SealInit()</b> returns 0 on error or <b>npubk</b> if successful.</p>
<p><b>EVP_SealUpdate()</b> and <b>EVP_SealFinal()</b> return 1 for success and 0 for failure.</p> <h2>NOTES</h2>
<p>Because a random secret key is generated the random number generator must be seeded when <b>EVP_SealInit()</b> is called. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p>
<p>The public key must be RSA because it is the only OpenSSL public key algorithm that supports key transport.</p>
<p>Envelope encryption is the usual method of using public key encryption on large amounts of data, this is because public key encryption is slow but symmetric encryption is fast. So symmetric encryption is used for bulk encryption and the small random symmetric key used is transferred using public key encryption.</p>
<p>It is possible to call <b>EVP_SealInit()</b> twice in the same way as <b>EVP_EncryptInit()</b>. The first call should have <b>npubk</b> set to 0 and (after setting any cipher parameters) it should be called again with <b>type</b> set to NULL.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>EVP_EncryptInit</b>(3), <b>EVP_OpenInit</b>(3), <b>RAND</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
