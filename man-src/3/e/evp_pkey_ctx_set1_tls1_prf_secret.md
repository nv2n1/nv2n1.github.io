---
title: "EVP_PKEY_CTX_set1_tls1_prf_secret(3)"
name: "evp_pkey_ctx_set1_tls1_prf_secret"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_set1_tls1_prf_secret/"
description: "EVP_PKEY_CTX_set_tls1_prf_md, EVP_PKEY_CTX_set1_tls1_prf_secret, EVP_PKEY_CTX_add1_tls1_prf_seed – TLS PRF key derivation algorithm"
---

<p>EVP_PKEY_CTX_set_tls1_prf_md, EVP_PKEY_CTX_set1_tls1_prf_secret, EVP_PKEY_CTX_add1_tls1_prf_seed – TLS PRF key derivation algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/kdf.h&gt;
 int EVP_PKEY_CTX_set_tls1_prf_md(EVP_PKEY_CTX *pctx, const EVP_MD *md);
 int EVP_PKEY_CTX_set1_tls1_prf_secret(EVP_PKEY_CTX *pctx,
                                       unsigned char *sec, int seclen);
 int EVP_PKEY_CTX_add1_tls1_prf_seed(EVP_PKEY_CTX *pctx,
                                     unsigned char *seed, int seedlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_TLS1_PRF</b> algorithm implements the PRF key derivation function for TLS. It has no associated private key and only implements key derivation using <b>EVP_PKEY_derive</b>(3).</p>
<p><b>EVP_PKEY_set_tls1_prf_md()</b> sets the message digest associated with the TLS PRF. <b>EVP_md5_sha1()</b> is treated as a special case which uses the PRF algorithm using both <b>MD5</b> and <b>SHA1</b> as used in TLS 1.0 and 1.1.</p>
<p><b>EVP_PKEY_CTX_set_tls1_prf_secret()</b> sets the secret value of the TLS PRF to <b>seclen</b> bytes of the buffer <b>sec</b>. Any existing secret value is replaced and any seed is reset.</p>
<p><b>EVP_PKEY_CTX_add1_tls1_prf_seed()</b> sets the seed to <b>seedlen</b> bytes of <b>seed</b>. If a seed is already set it is appended to the existing value.</p> <h2>STRING CTRLS</h2>
<p>The TLS PRF also supports string based control operations using <b>EVP_PKEY_CTX_ctrl_str</b>(3). The <b>type</b> parameter &quot;md&quot; uses the supplied <b>value</b> as the name of the digest algorithm to use. The <b>type</b> parameters &quot;secret&quot; and &quot;seed&quot; use the supplied <b>value</b> parameter as a secret or seed value. The names &quot;hexsecret&quot; and &quot;hexseed&quot; are similar except they take a hex string which is converted to binary.</p> <h2>NOTES</h2>
<p>A context for the TLS PRF can be obtained by calling:</p>

<pre> EVP_PKEY_CTX *pctx = EVP_PKEY_CTX_new_id(EVP_PKEY_TLS1_PRF, NULL);
</pre>
<p>The digest, secret value and seed must be set before a key is derived or an error occurs.</p>
<p>The total length of all seeds cannot exceed 1024 bytes in length: this should be more than enough for any normal use of the TLS PRF.</p>
<p>The output length of the PRF is specified by the length parameter in the <b>EVP_PKEY_derive()</b> function. Since the output length is variable, setting the buffer to <b>NULL</b> is not meaningful for the TLS PRF.</p> <h2>RETURN VALUES</h2>
<p>All these functions return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2>
<p>This example derives 10 bytes using SHA-256 with the secret key &quot;secret&quot; and seed value &quot;seed&quot;:</p>

<pre> EVP_PKEY_CTX *pctx;
 unsigned char out[10];
 size_t outlen = sizeof(out);
 pctx = EVP_PKEY_CTX_new_id(EVP_PKEY_TLS1_PRF, NULL);
 if (EVP_PKEY_derive_init(pctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_tls1_prf_md(pctx, EVP_sha256()) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set1_tls1_prf_secret(pctx, &quot;secret&quot;, 6) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_add1_tls1_prf_seed(pctx, &quot;seed&quot;, 4) &lt;= 0)
     /* Error */
 if (EVP_PKEY_derive(pctx, out, &amp;outlen) &lt;= 0)
     /* Error */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_ctrl_str</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>All of the functions described here were converted from macros to functions in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
