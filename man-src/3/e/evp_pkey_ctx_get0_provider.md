---
title: "EVP_PKEY_CTX_get0_provider(3)"
name: "evp_pkey_ctx_get0_provider"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_get0_provider/"
description: "EVP_PKEY_CTX_get0_libctx, EVP_PKEY_CTX_get0_propq, EVP_PKEY_CTX_get0_provider – functions for getting diverse information from an EVP_PKEY_CTX"
---

<p>EVP_PKEY_CTX_get0_libctx, EVP_PKEY_CTX_get0_propq, EVP_PKEY_CTX_get0_provider – functions for getting diverse information from an EVP_PKEY_CTX</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 OSSL_LIB_CTX *EVP_PKEY_CTX_get0_libctx(EVP_PKEY_CTX *ctx);
 const char *EVP_PKEY_CTX_get0_propq(const EVP_PKEY_CTX *ctx);
 const OSSL_PROVIDER *EVP_PKEY_CTX_get0_provider(const EVP_PKEY_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_CTX_get0_libctx()</b> and <b>EVP_PKEY_CTX_get0_propq()</b> obtain the OSSL_LIB_CTX and property query string values respectively that were associated with the EVP_PKEY_CTX when it was constructed.</p>
<p><b>EVP_PKEY_CTX_get0_provider()</b> returns the provider associated with the ongoing <b>EVP_PKEY_CTX</b> operation.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_CTX_get0_libctx()</b> and <b>EVP_PKEY_CTX_get0_propq()</b> functions return the OSSL_LIB_CTX and property query string associated with the EVP_PKEY_CTX or NULL if they are not set. The returned values should not be freed by the caller.</p>
<p><b>EVP_PKEY_CTX_get0_provider()</b> returns a provider if an operation performed by a provider is ongoing, otherwise NULL.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3)</p> <h2>HISTORY</h2>
<p>All functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
