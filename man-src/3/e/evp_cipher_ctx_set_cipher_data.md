---
title: "EVP_CIPHER_CTX_set_cipher_data(3)"
name: "evp_cipher_ctx_set_cipher_data"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_cipher_ctx_set_cipher_data/"
description: "EVP_CIPHER_CTX_get_cipher_data, EVP_CIPHER_CTX_set_cipher_data – Routines to inspect and modify EVP_CIPHER_CTX objects"
---

<p>EVP_CIPHER_CTX_get_cipher_data, EVP_CIPHER_CTX_set_cipher_data – Routines to inspect and modify EVP_CIPHER_CTX objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 void *EVP_CIPHER_CTX_get_cipher_data(const EVP_CIPHER_CTX *ctx);
 void *EVP_CIPHER_CTX_set_cipher_data(EVP_CIPHER_CTX *ctx, void *cipher_data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_CIPHER_CTX_get_cipher_data()</b> function returns a pointer to the cipher data relevant to EVP_CIPHER_CTX. The contents of this data is specific to the particular implementation of the cipher. The data is automatically allocated and freed by OpenSSL, so applications should not normally free this directly (but see below).</p>
<p>The <b>EVP_CIPHER_CTX_set_cipher_data()</b> function allows an application to replace the cipher data with new data. A pointer to any existing cipher data is returned from this function. If the old data is no longer required then it should be freed through a call to <b>OPENSSL_free()</b>.</p> <h2>RETURN VALUES</h2>
<p>The <b>EVP_CIPHER_CTX_get_cipher_data()</b> function returns a pointer to the current cipher data for the EVP_CIPHER_CTX.</p>
<p>The <b>EVP_CIPHER_CTX_set_cipher_data()</b> function returns a pointer to the old cipher data for the EVP_CIPHER_CTX.</p> <h2>HISTORY</h2>
<p>The <b>EVP_CIPHER_CTX_get_cipher_data()</b> and <b>EVP_CIPHER_CTX_set_cipher_data()</b> functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
