---
title: "EVP_PKEY_CTX_get0_peerkey(3)"
name: "evp_pkey_ctx_get0_peerkey"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_get0_peerkey/"
description: "EVP_PKEY_CTX_get0_pkey, EVP_PKEY_CTX_get0_peerkey – functions for accessing the EVP_PKEY associated with an EVP_PKEY_CTX"
---

<p>EVP_PKEY_CTX_get0_pkey, EVP_PKEY_CTX_get0_peerkey – functions for accessing the EVP_PKEY associated with an EVP_PKEY_CTX</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 EVP_PKEY *EVP_PKEY_CTX_get0_pkey(EVP_PKEY_CTX *ctx);
 EVP_PKEY *EVP_PKEY_CTX_get0_peerkey(EVP_PKEY_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_CTX_get0_pkey()</b> is used to access the <b>EVP_PKEY</b> associated with the given <b>EVP_PKEY_CTX</b> <i>ctx</i>. The <b>EVP_PKEY</b> obtained is the one used for creating the <b>EVP_PKEY_CTX</b> using either <b>EVP_PKEY_CTX_new</b>(3) or <b>EVP_PKEY_CTX_new_from_pkey</b>(3).</p>
<p><b>EVP_PKEY_CTX_get0_peerkey()</b> is used to access the peer <b>EVP_PKEY</b> associated with the given <b>EVP_PKEY_CTX</b> <i>ctx</i>. The peer <b>EVP_PKEY</b> obtained is the one set using either <b>EVP_PKEY_derive_set_peer</b>(3) or <b>EVP_PKEY_derive_set_peer_ex</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_CTX_get0_pkey()</b> returns the <b>EVP_PKEY</b> associated with the EVP_PKEY_CTX or NULL if it is not set.</p>
<p><b>EVP_PKEY_CTX_get0_peerkey()</b> returns the peer <b>EVP_PKEY</b> associated with the EVP_PKEY_CTX or NULL if it is not set.</p>
<p>The returned EVP_PKEY objects are owned by the EVP_PKEY_CTX, and therefore should not explicitly be freed by the caller.</p>
<p>These functions do not affect the EVP_PKEY reference count. They merely act as getter functions, and should be treated as such.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_new_from_pkey</b>(3), <b>EVP_PKEY_derive_set_peer</b>(3), <b>EVP_PKEY_derive_set_peer_ex</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
