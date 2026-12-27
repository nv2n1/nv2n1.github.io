---
title: "EVP_PKEY_decrypt_init_ex(3)"
name: "evp_pkey_decrypt_init_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_decrypt_init_ex/"
description: "EVP_PKEY_decrypt_init, EVP_PKEY_decrypt_init_ex, EVP_PKEY_decrypt – decrypt using a public key algorithm"
---

<p>EVP_PKEY_decrypt_init, EVP_PKEY_decrypt_init_ex, EVP_PKEY_decrypt – decrypt using a public key algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_decrypt_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_decrypt_init_ex(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_decrypt(EVP_PKEY_CTX *ctx,
                      unsigned char *out, size_t *outlen,
                      const unsigned char *in, size_t inlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_decrypt_init()</b> function initializes the public key algorithm context <i>ctx</i> for a decryption operation. A key must already be associated with <i>ctx</i>; this is normally done by creating it with <b>EVP_PKEY_CTX_new</b>(3) or <b>EVP_PKEY_CTX_new_from_pkey</b>(3).</p>
<p>The <b>EVP_PKEY_decrypt_init_ex()</b> function is the same as <b>EVP_PKEY_decrypt_init()</b> but additionally sets the algorithm-specific <i>params</i>.</p>
<p>The <b>EVP_PKEY_decrypt()</b> function performs a public key decryption operation using <i>ctx</i>. The data to be decrypted is specified using the <i>in</i> and <i>inlen</i> parameters. If <i>out</i> is NULL then the minimum required size of the output buffer is written to the <i>*outlen</i> parameter.</p>
<p>If <i>out</i> is not NULL then before the call the <i>*outlen</i> parameter must contain the length of the <i>out</i> buffer. If the call is successful the decrypted data is written to <i>out</i> and the amount of the decrypted data written to <i>*outlen</i>, otherwise an error is returned.</p> <h2>NOTES</h2>
<p>After the call to <b>EVP_PKEY_decrypt_init()</b> algorithm specific control operations can be performed to set any appropriate parameters for the operation. These operations can be included in the <b>EVP_PKEY_decrypt_init_ex()</b> call.</p>
<p>The function <b>EVP_PKEY_decrypt()</b> can be called more than once on the same context if several operations are performed using the same parameters.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_decrypt_init()</b>, <b>EVP_PKEY_decrypt_init_ex()</b> and <b>EVP_PKEY_decrypt()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>WARNINGS</h2>
<p>In OpenSSL versions before 3.2.0, when used in PKCS#1 v1.5 padding, both the return value from the <b>EVP_PKEY_decrypt()</b> and the <b>outlen</b> provided information useful in mounting a Bleichenbacher attack against the used private key. They had to be processed in a side-channel free way.</p>
<p>Since version 3.2.0, the <b>EVP_PKEY_decrypt()</b> method when used with PKCS#1 v1.5 padding as implemented in the <b>default</b> provider implements the implicit rejection mechanism (see <b>OSSL_ASYM_CIPHER_PARAM_IMPLICIT_REJECTION</b> in <b>provider-asym_cipher</b>(7)). That means it doesn't return an error when it detects an error in padding, instead it returns a pseudo-randomly generated message, removing the need of side-channel secure code from applications using OpenSSL. If OpenSSL is configured to use a provider that doesn't implement implicit rejection, the code still needs to handle the returned values using side-channel free code. Side-channel free handling of the error stack can be performed using either a pair of unconditional <b>ERR_set_mark</b>(3) and <b>ERR_pop_to_mark</b>(3) calls or by using the <b>ERR_clear_error</b>(3) call.</p> <h2>EXAMPLES</h2>
<p>Decrypt data using OAEP (for RSA keys):</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 unsigned char *out, *in;
 size_t outlen, inlen;
 EVP_PKEY *key;
 /*
  * NB: assumes key, in, inlen are already set up
  * and that key is an RSA private key
  */
 ctx = EVP_PKEY_CTX_new_from_pkey(NULL, key, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_decrypt_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_PKCS1_OAEP_PADDING) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_decrypt(ctx, NULL, &amp;outlen, in, inlen) &lt;= 0)
     /* Error */
 out = OPENSSL_malloc(outlen);
 if (!out)
     /* malloc failure */
 if (EVP_PKEY_decrypt(ctx, out, &amp;outlen, in, inlen) &lt;= 0)
     /* Error */
 /* Decrypted data is outlen bytes written to buffer out */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_verify_recover</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
