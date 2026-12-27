---
title: "EVP_CIPHER_CTX_set_algor_params(3)"
name: "evp_cipher_ctx_set_algor_params"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_cipher_ctx_set_algor_params/"
description: "EVP_CIPHER_CTX_get_algor, EVP_CIPHER_CTX_get_algor_params, EVP_CIPHER_CTX_set_algor_params, EVP_PKEY_CTX_get_algor, EVP_PKEY_CTX_get_algor_params, EVP_PKEY_CTX_set_algor_params – pass AlgorithmIdentifier and its params to/from algorithm implementations"
---

<p>EVP_CIPHER_CTX_get_algor, EVP_CIPHER_CTX_get_algor_params, EVP_CIPHER_CTX_set_algor_params, EVP_PKEY_CTX_get_algor, EVP_PKEY_CTX_get_algor_params, EVP_PKEY_CTX_set_algor_params – pass AlgorithmIdentifier and its params to/from algorithm implementations</p> <h2>SYNOPSIS</h2>
<pre><code> int EVP_TYPE_CTX_get_algor(EVP_TYPE_CTX *ctx, X509_ALGOR **alg);
 int EVP_TYPE_CTX_get_algor_params(EVP_TYPE_CTX *ctx, X509_ALGOR *alg);
 int EVP_TYPE_CTX_set_algor_params(EVP_TYPE_CTX *ctx, const X509_ALGOR *alg);</code></pre><h2>DESCRIPTION</h2>
<p>In the description here and the &quot;SYNOPSIS&quot; above, <b><i>TYPE</i></b><b></b> is used as a placeholder for any EVP operation type.</p>
<p><b>EVP_</b><b><i>TYPE</i></b><b>_CTX_get_algor</b>() attempts to retrieve a complete AlgorithmIdentifier from the <b>EVP_</b><b><i>TYPE</i></b> implementation, and populates <i>*alg</i> with it. If <i>alg</i> is NULL, calling this function will serve to see if calling this function is supported at all by the <b>EVP_</b><b><i>TYPE</i></b><b></b> implementation. If <i>*alg</i> is NULL, space will be allocated automatically, and assigned to <i>*alg</i>.</p>
<p><b>EVP_</b><b><i>TYPE</i></b><b>_CTX_get_algor_params</b>() attempts to retrieve the <i>parameters</i> part of an AlgorithmIdentifier from the <b>EVP_</b><b><i>TYPE</i></b> implementation, and populates <i>alg-</i>parameters&gt; with it. If <i>alg</i> is NULL, calling this function will serve to see if calling this function is supported at all by the <b>EVP_</b><b><i>TYPE</i></b><b></b> implementation. If <i>alg-&gt;parameters</i> is NULL, space will be allocated automatically, and assigned to <i>alg-&gt;parameters</i>. If <i>alg-&gt;parameters</i> is not NULL, its previous contents will be overwritten with the retrieved AlgorithmIdentifier parameters. Beware!</p>
<p><b>EVP_</b><b><i>TYPE</i></b><b>_CTX_set_algor_params</b>() attempts to pass <i>alg-&gt;parameters</i> to the <b>EVP_</b><b><i>TYPE</i></b> implementation. If <i>alg</i> is NULL, calling this function will serve to see if calling this function is supported at all by the <b>EVP_</b><b><i>TYPE</i></b><b></b> implementation.</p> <h2>RETURN VALUES</h2>
<p>All functions return 1 for success, and 0 or a negative number if an error occurs. In particular, -2 is returned when the function isn't supported by the <b>EVP_</b><b><i>TYPE</i></b> implementation.</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
