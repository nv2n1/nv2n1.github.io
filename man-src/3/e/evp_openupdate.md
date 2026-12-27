---
title: "EVP_OpenUpdate(3)"
name: "evp_openupdate"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_openupdate/"
description: "EVP_OpenInit, EVP_OpenUpdate, EVP_OpenFinal – EVP envelope decryption"
---

<p>EVP_OpenInit, EVP_OpenUpdate, EVP_OpenFinal – EVP envelope decryption</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_OpenInit(EVP_CIPHER_CTX *ctx, EVP_CIPHER *type, unsigned char *ek,
                  int ekl, unsigned char *iv, EVP_PKEY *priv);
 int EVP_OpenUpdate(EVP_CIPHER_CTX *ctx, unsigned char *out,
                    int *outl, unsigned char *in, int inl);
 int EVP_OpenFinal(EVP_CIPHER_CTX *ctx, unsigned char *out, int *outl);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP envelope routines are a high-level interface to envelope decryption. They decrypt a public key encrypted symmetric key and then decrypt data using it.</p>
<p><b>EVP_OpenInit()</b> initializes a cipher context <b>ctx</b> for decryption with cipher <b>type</b>. It decrypts the encrypted symmetric key of length <b>ekl</b> bytes passed in the <b>ek</b> parameter using the private key <b>priv</b>. The IV is supplied in the <b>iv</b> parameter.</p>
<p><b>EVP_OpenUpdate()</b> and <b>EVP_OpenFinal()</b> have exactly the same properties as the <b>EVP_DecryptUpdate()</b> and <b>EVP_DecryptFinal()</b> routines, as documented on the <b>EVP_EncryptInit</b>(3) manual page.</p> <h2>NOTES</h2>
<p>It is possible to call <b>EVP_OpenInit()</b> twice in the same way as <b>EVP_DecryptInit()</b>. The first call should have <b>priv</b> set to NULL and (after setting any cipher parameters) it should be called again with <b>type</b> set to NULL.</p>
<p>If the cipher passed in the <b>type</b> parameter is a variable length cipher then the key length will be set to the value of the recovered key length. If the cipher is a fixed length cipher then the recovered key length must match the fixed cipher length.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_OpenInit()</b> returns 0 on error or a non zero integer (actually the recovered secret key size) if successful.</p>
<p><b>EVP_OpenUpdate()</b> returns 1 for success or 0 for failure.</p>
<p><b>EVP_OpenFinal()</b> returns 0 if the decrypt failed or 1 for success.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>EVP_EncryptInit</b>(3), <b>EVP_SealInit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
