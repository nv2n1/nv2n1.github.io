---
title: "EVP_CIPHER_CTX_get_original_iv(3)"
name: "evp_cipher_ctx_get_original_iv"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_cipher_ctx_get_original_iv/"
description: "EVP_CIPHER_CTX_get_original_iv, EVP_CIPHER_CTX_get_updated_iv, EVP_CIPHER_CTX_iv, EVP_CIPHER_CTX_original_iv, EVP_CIPHER_CTX_iv_noconst – Routines to inspect EVP_CIPHER_CTX IV data"
---

<p>EVP_CIPHER_CTX_get_original_iv, EVP_CIPHER_CTX_get_updated_iv, EVP_CIPHER_CTX_iv, EVP_CIPHER_CTX_original_iv, EVP_CIPHER_CTX_iv_noconst – Routines to inspect EVP_CIPHER_CTX IV data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_CIPHER_CTX_get_original_iv(EVP_CIPHER_CTX *ctx, void *buf, size_t len);
 int EVP_CIPHER_CTX_get_updated_iv(EVP_CIPHER_CTX *ctx, void *buf, size_t len);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> const unsigned char *EVP_CIPHER_CTX_iv(const EVP_CIPHER_CTX *ctx);
 const unsigned char *EVP_CIPHER_CTX_original_iv(const EVP_CIPHER_CTX *ctx);
 unsigned char *EVP_CIPHER_CTX_iv_noconst(EVP_CIPHER_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_CIPHER_CTX_get_original_iv()</b> and <b>EVP_CIPHER_CTX_get_updated_iv()</b> copy initialization vector (IV) information from the <b>EVP_CIPHER_CTX</b> into the caller-supplied buffer. <b>EVP_CIPHER_CTX_get_iv_length</b>(3) can be used to determine an appropriate buffer size, and if the supplied buffer is too small, an error will be returned (and no data copied). <b>EVP_CIPHER_CTX_get_original_iv()</b> accesses the (&quot;original&quot;) IV that was supplied when the <b>EVP_CIPHER_CTX</b> was initialized, and <b>EVP_CIPHER_CTX_get_updated_iv()</b> accesses the current &quot;IV state&quot; of the cipher, which is updated during cipher operation for certain cipher modes (e.g., CBC and OFB).</p>
<p>The functions <b>EVP_CIPHER_CTX_iv()</b>, <b>EVP_CIPHER_CTX_original_iv()</b>, and <b>EVP_CIPHER_CTX_iv_noconst()</b> are deprecated functions that provide similar (at a conceptual level) functionality. <b>EVP_CIPHER_CTX_iv()</b> returns a pointer to the beginning of the &quot;IV state&quot; as maintained internally in the <b>EVP_CIPHER_CTX</b>; <b>EVP_CIPHER_CTX_original_iv()</b> returns a pointer to the beginning of the (&quot;original&quot;) IV, as maintained by the <b>EVP_CIPHER_CTX</b>, that was provided when the <b>EVP_CIPHER_CTX</b> was initialized; and <b>EVP_CIPHER_CTX_get_iv_noconst()</b> is the same as <b>EVP_CIPHER_CTX_iv()</b> but has a different return type for the pointer.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_CIPHER_CTX_get_original_iv()</b> and <b>EVP_CIPHER_CTX_get_updated_iv()</b> return 1 on success and 0 on failure.</p>
<p>The functions <b>EVP_CIPHER_CTX_iv()</b>, <b>EVP_CIPHER_CTX_original_iv()</b>, and <b>EVP_CIPHER_CTX_iv_noconst()</b> return a pointer to an IV as an array of bytes on success, and NULL on failure.</p> <h2>HISTORY</h2>
<p><b>EVP_CIPHER_CTX_get_original_iv()</b> and <b>EVP_CIPHER_CTX_get_updated_iv()</b> were added in OpenSSL 3.0.0.</p>
<p><b>EVP_CIPHER_CTX_iv()</b>, <b>EVP_CIPHER_CTX_original_iv()</b>, and <b>EVP_CIPHER_CTX_iv_noconst()</b> were added in OpenSSL 1.1.0, and were deprecated in OpenSSL 3.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
