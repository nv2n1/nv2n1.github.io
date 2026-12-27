---
title: "EVP_PKEY_CTX_set_scrypt_maxmem_bytes(3)"
name: "evp_pkey_ctx_set_scrypt_maxmem_bytes"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_set_scrypt_maxmem_bytes/"
description: "EVP_PKEY_CTX_set1_scrypt_salt, EVP_PKEY_CTX_set_scrypt_N, EVP_PKEY_CTX_set_scrypt_r, EVP_PKEY_CTX_set_scrypt_p, EVP_PKEY_CTX_set_scrypt_maxmem_bytes – EVP_PKEY scrypt KDF support functions"
---

<p>EVP_PKEY_CTX_set1_scrypt_salt, EVP_PKEY_CTX_set_scrypt_N, EVP_PKEY_CTX_set_scrypt_r, EVP_PKEY_CTX_set_scrypt_p, EVP_PKEY_CTX_set_scrypt_maxmem_bytes – EVP_PKEY scrypt KDF support functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/kdf.h&gt;
 int EVP_PKEY_CTX_set1_scrypt_salt(EVP_PKEY_CTX *pctx, unsigned char *salt,
                                   int saltlen);
 int EVP_PKEY_CTX_set_scrypt_N(EVP_PKEY_CTX *pctx, uint64_t N);
 int EVP_PKEY_CTX_set_scrypt_r(EVP_PKEY_CTX *pctx, uint64_t r);
 int EVP_PKEY_CTX_set_scrypt_p(EVP_PKEY_CTX *pctx, uint64_t p);
 int EVP_PKEY_CTX_set_scrypt_maxmem_bytes(EVP_PKEY_CTX *pctx,
                                          uint64_t maxmem);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to set up the necessary data to use the scrypt KDF. For more information on scrypt, see <b>EVP_KDF-SCRYPT</b>(7).</p>
<p><b>EVP_PKEY_CTX_set1_scrypt_salt()</b> sets the <b>saltlen</b> bytes long salt value.</p>
<p><b>EVP_PKEY_CTX_set_scrypt_N()</b>, <b>EVP_PKEY_CTX_set_scrypt_r()</b> and <b>EVP_PKEY_CTX_set_scrypt_p()</b> configure the work factors N, r and p.</p>
<p><b>EVP_PKEY_CTX_set_scrypt_maxmem_bytes()</b> sets how much RAM key derivation may maximally use, given in bytes. If RAM is exceeded because the load factors are chosen too high, the key derivation will fail.</p> <h2>STRING CTRLS</h2>
<p>scrypt also supports string based control operations via <b>EVP_PKEY_CTX_ctrl_str</b>(3). Similarly, the <b>salt</b> can either be specified using the <b>type</b> parameter &quot;salt&quot; or in hex encoding by using the &quot;hexsalt&quot; parameter. The work factors <b>N</b>, <b>r</b> and <b>p</b> as well as <b>maxmem_bytes</b> can be set by using the parameters &quot;N&quot;, &quot;r&quot;, &quot;p&quot; and &quot;maxmem_bytes&quot;, respectively.</p> <h2>NOTES</h2>
<p>There is a newer generic API for KDFs, <b>EVP_KDF</b>(3), which is preferred over the EVP_PKEY method.</p>
<p>The scrypt KDF also uses <b>EVP_PKEY_CTX_set1_pbe_pass()</b> as well as the value from the string controls &quot;pass&quot; and &quot;hexpass&quot;. See <b>EVP_PKEY_CTX_set1_pbe_pass</b>(3).</p> <h2>RETURN VALUES</h2>
<p>All these functions return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>SEE ALSO</h2>
<p><b>EVP_KDF</b>(3) <b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_ctrl_str</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>All of the functions described here were converted from macros to functions in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
