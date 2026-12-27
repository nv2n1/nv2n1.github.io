---
title: "EVP_PKCS82PKEY_ex(3)"
name: "evp_pkcs82pkey_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkcs82pkey_ex/"
description: "EVP_PKEY2PKCS8, EVP_PKCS82PKEY_ex, EVP_PKCS82PKEY – Convert a private key to/from PKCS8"
---

<p>EVP_PKEY2PKCS8, EVP_PKCS82PKEY_ex, EVP_PKCS82PKEY – Convert a private key to/from PKCS8</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 PKCS8_PRIV_KEY_INFO *EVP_PKEY2PKCS8(const EVP_PKEY *pkey);
 EVP_PKEY *EVP_PKCS82PKEY(const PKCS8_PRIV_KEY_INFO *p8);
 EVP_PKEY *EVP_PKCS82PKEY_ex(const PKCS8_PRIV_KEY_INFO *p8, OSSL_LIB_CTX *libctx,
                             const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY2PKCS8()</b> converts a private key <i>pkey</i> into a returned PKCS8 object.</p>
<p><b>EVP_PKCS82PKEY_ex()</b> converts a PKCS8 object <i>p8</i> into a returned private key. It uses <i>libctx</i> and <i>propq</i> when fetching algorithms.</p>
<p><b>EVP_PKCS82PKEY()</b> is similar to <b>EVP_PKCS82PKEY_ex()</b> but uses default values of NULL for the <i>libctx</i> and <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY2PKCS8()</b> returns a PKCS8 object on success. <b>EVP_PKCS82PKEY()</b> and <b>EVP_PKCS82PKEY_ex()</b> return a private key on success.</p>
<p>All functions return NULL if the operation fails.</p> <h2>SEE ALSO</h2>
<p><b>PKCS8_pkey_add1_attr</b>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
