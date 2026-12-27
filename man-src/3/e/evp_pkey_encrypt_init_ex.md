---
title: "EVP_PKEY_encrypt_init_ex(3)"
name: "evp_pkey_encrypt_init_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_encrypt_init_ex/"
description: "EVP_PKEY_encrypt_init_ex, EVP_PKEY_encrypt_init, EVP_PKEY_encrypt – encrypt using a public key algorithm"
---

<p>EVP_PKEY_encrypt_init_ex, EVP_PKEY_encrypt_init, EVP_PKEY_encrypt – encrypt using a public key algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_encrypt_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_encrypt_init_ex(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_encrypt(EVP_PKEY_CTX *ctx,
                      unsigned char *out, size_t *outlen,
                      const unsigned char *in, size_t inlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_encrypt_init()</b> function initializes the public key algorithm context <i>ctx</i> for an encryption operation. A key must already be associated with <i>ctx</i>; this is normally done by creating it with <b>EVP_PKEY_CTX_new</b>(3) or <b>EVP_PKEY_CTX_new_from_pkey</b>(3).</p>
<p>The <b>EVP_PKEY_encrypt_init_ex()</b> function is the same as <b>EVP_PKEY_encrypt_init()</b> but additionally sets the algorithm-specific <i>params</i>.</p>
<p>The <b>EVP_PKEY_encrypt()</b> function performs a public key encryption operation using <b>ctx</b>. The data to be encrypted is specified using the <b>in</b> and <b>inlen</b> parameters. If <b>out</b> is <b>NULL</b> then the maximum size of the output buffer is written to the <b>outlen</b> parameter. If <b>out</b> is not <b>NULL</b> then before the call the <b>outlen</b> parameter should contain the length of the <b>out</b> buffer, if the call is successful the encrypted data is written to <b>out</b> and the amount of data written to <b>outlen</b>.</p> <h2>NOTES</h2>
<p>After the call to <b>EVP_PKEY_encrypt_init()</b> algorithm specific control operations can be performed to set any appropriate parameters for the operation. These operations can be included in the <b>EVP_PKEY_encrypt_init_ex()</b> call.</p>
<p>The function <b>EVP_PKEY_encrypt()</b> can be called more than once on the same context if several operations are performed using the same parameters.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_encrypt_init()</b>, <b>EVP_PKEY_encrypt_init_ex()</b> and <b>EVP_PKEY_encrypt()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2>
<p>Encrypt data using OAEP (for RSA keys). See also <b>PEM_read_PUBKEY</b>(3) or <b>d2i_X509</b>(3) for means to load a public key.</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 unsigned char *out, *in;
 size_t outlen, inlen;
 EVP_PKEY *key;
 /*
  * NB: assumes key, in, inlen are already set up,
  * and that key is an RSA public key
  */
 ctx = EVP_PKEY_CTX_new_from_pkey(NULL, key, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_encrypt_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_PKCS1_OAEP_PADDING) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_encrypt(ctx, NULL, &amp;outlen, in, inlen) &lt;= 0)
     /* Error */
 out = OPENSSL_malloc(outlen);
 if (!out)
     /* malloc failure */
 if (EVP_PKEY_encrypt(ctx, out, &amp;outlen, in, inlen) &lt;= 0)
     /* Error */
 /* Encrypted data is outlen bytes written to buffer out */
</pre> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_verify_recover</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
