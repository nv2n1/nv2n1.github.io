---
title: "evp_cipher_ctx_set_app_data(3)"
name: "evp_cipher_ctx_set_app_data"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_cipher_ctx_set_app_data/"
description: "EVP_CIPHER_CTX_get_app_data, EVP_CIPHER_CTX_set_app_data – Routines to inspect and modify application data related to EVP_CIPHER_CTX"
---

<p>EVP_CIPHER_CTX_get_app_data, EVP_CIPHER_CTX_set_app_data – Routines to inspect and modify application data related to EVP_CIPHER_CTX</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 void *EVP_CIPHER_CTX_get_app_data(const EVP_CIPHER_CTX *ctx);
 void EVP_CIPHER_CTX_set_app_data(EVP_CIPHER_CTX *ctx, void *data);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>EVP_CIPHER_CTX_set_app_data()</b> and <b>EVP_CIPHER_CTX_get_app_data()</b> associate an opaque, application-defined pointer with an EVP_CIPHER_CTX object.</p>
<p>This pointer is not interpreted by the library and is reserved entirely for use by the application. It may be used to store arbitrary context or state that needs to be accessible wherever the corresponding EVP_CIPHER_CTX is available.</p> <h2>RETURN VALUES</h2>
<p>The <b>EVP_CIPHER_CTX_get_app_data()</b> function returns a opaque pointer to the current application data for the EVP_CIPHER_CTX.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
