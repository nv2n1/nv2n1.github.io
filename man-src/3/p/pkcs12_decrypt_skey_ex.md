---
title: "PKCS12_decrypt_skey_ex(3)"
name: "pkcs12_decrypt_skey_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_decrypt_skey_ex/"
description: "PKCS12_decrypt_skey, PKCS12_decrypt_skey_ex – PKCS12 shrouded keyBag decrypt functions"
---

<p>PKCS12_decrypt_skey, PKCS12_decrypt_skey_ex – PKCS12 shrouded keyBag decrypt functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 PKCS8_PRIV_KEY_INFO *PKCS12_decrypt_skey(const PKCS12_SAFEBAG *bag,
                                          const char *pass, int passlen);
 PKCS8_PRIV_KEY_INFO *PKCS12_decrypt_skey_ex(const PKCS12_SAFEBAG *bag,
                                             const char *pass, int passlen,
                                             OSSL_LIB_CTX *ctx,
                                             const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_decrypt_skey()</b> Decrypt the PKCS#8 shrouded keybag contained within <i>bag</i> using the supplied password <i>pass</i> of length <i>passlen</i>.</p>
<p><b>PKCS12_decrypt_skey_ex()</b> is similar to the above but allows for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p> <h2>RETURN VALUES</h2>
<p>Both functions will return the decrypted key or NULL if an error occurred.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 7292 (&lt;https://tools.ietf.org/html/rfc7292&gt;)</p> <h2>SEE ALSO</h2>
<p><b>PKCS8_decrypt_ex</b>(3), <b>PKCS8_encrypt_ex</b>(3), <b>PKCS12_add_key_ex</b>(3), <b>PKCS12_SAFEBAG_create_pkcs8_encrypt_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>PKCS12_decrypt_skey_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
