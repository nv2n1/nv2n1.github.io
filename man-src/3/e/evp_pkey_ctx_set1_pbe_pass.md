---
title: "EVP_PKEY_CTX_set1_pbe_pass(3)"
name: "evp_pkey_ctx_set1_pbe_pass"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_set1_pbe_pass/"
description: "EVP_PKEY_CTX_set1_pbe_pass – generic KDF support functions"
---

<p>EVP_PKEY_CTX_set1_pbe_pass – generic KDF support functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/kdf.h&gt;
 int EVP_PKEY_CTX_set1_pbe_pass(EVP_PKEY_CTX *pctx, unsigned char *pass,
                                int passlen);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are generic support functions for all KDF algorithms.</p>
<p><b>EVP_PKEY_CTX_set1_pbe_pass()</b> sets the password to the <b>passlen</b> first bytes from <b>pass</b>.</p> <h2>STRING CTRLS</h2>
<p>There is also support for string based control operations via <b>EVP_PKEY_CTX_ctrl_str</b>(3). The <b>password</b> can be directly specified using the <b>type</b> parameter &quot;pass&quot; or given in hex encoding using the &quot;hexpass&quot; parameter.</p> <h2>RETURN VALUES</h2>
<p>All these functions return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_ctrl_str</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p><b>EVP_PKEY_CTX_set1_pbe_pass()</b> was converted from a macro to a function in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
