---
title: "EVP_PKEY_auth_decapsulate_init(3)"
name: "evp_pkey_auth_decapsulate_init"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_auth_decapsulate_init/"
description: "EVP_PKEY_decapsulate_init, EVP_PKEY_auth_decapsulate_init, EVP_PKEY_decapsulate – Key decapsulation using a KEM algorithm with a private key"
---

<p>EVP_PKEY_decapsulate_init, EVP_PKEY_auth_decapsulate_init, EVP_PKEY_decapsulate – Key decapsulation using a KEM algorithm with a private key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_decapsulate_init(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_auth_decapsulate_init(EVP_PKEY_CTX *ctx, EVP_PKEY *authpub,
                                   const OSSL_PARAM params[]);
 int EVP_PKEY_decapsulate(EVP_PKEY_CTX *ctx,
                          unsigned char *unwrapped, size_t *unwrappedlen,
                          const unsigned char *wrapped, size_t wrappedlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_decapsulate_init()</b> function initializes a private key algorithm context <i>ctx</i> for a decapsulation operation and then sets the <i>params</i> on the context in the same way as calling <b>EVP_PKEY_CTX_set_params</b>(3). Note that <i>ctx</i> usually is produced using <b>EVP_PKEY_CTX_new_from_pkey</b>(3), specifying the private key to use.</p>
<p>The <b>EVP_PKEY_auth_decapsulate_init()</b> function is similar to <b>EVP_PKEY_decapsulate_init()</b> but also passes an <i>authpub</i> authentication public key that is used during decapsulation.</p>
<p>The <b>EVP_PKEY_decapsulate()</b> function performs a private key decapsulation operation using <i>ctx</i>. The data to be decapsulated is specified using the <i>wrapped</i> and <i>wrappedlen</i> parameters (which must both non-NULL).</p>
<p>The <i>wrapped</i> parameter is an output argument, to which the decapsulated shared secret is written. The shared secret may not match the peer's value even when decapsulation returns success. Instead, the shared secret must be used to derive a key that is used to authenticate data subsequently received from the peer. If <i>unwrapped</i> is NULL then the size of the output shared secret buffer is written to <i>*unwrappedlen</i> and no decapsulation is performed, this makes it possible to determine the required buffer size at run time. Otherwise, the decapsulated secret data is written to <i>unwrapped</i> and the length of shared secret is written to <i>*unwrappedlen</i>.</p>
<p>Note that the value pointed to by <i>unwrappedlen</i> (which must NOT be <b>NULL</b>) must be initialised to the length of <i>unwrapped</i>, so that the call can validate it is of sufficient size to hold the result of the operation.</p>
<p>Absent detailed prior knowledge of the internals of the specific KEM algorithm, callers SHOULD NOT assume that the returned shared secret is necessarily of the maximum possible length. The length returned via <i>*unwrappedlen</i> SHOULD be used to determine the actual length of the output.</p> <h2>NOTES</h2>
<p>After the call to <b>EVP_PKEY_decapsulate_init()</b> algorithm-specific parameters for the operation may be set or modified using <b>EVP_PKEY_CTX_set_params</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_decapsulate_init()</b>, <b>EVP_PKEY_auth_decapsulate_init()</b> and <b>EVP_PKEY_decapsulate()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the private key algorithm.</p> <h2>EXAMPLES</h2>
<p>Decapsulate data using RSA:</p>

<pre> #include &lt;openssl/evp.h&gt;
 /*
  * NB: assumes rsa_priv_key is an RSA private key,
  * and that in, inlen are already set up to contain encapsulated data.
  */
 EVP_PKEY_CTX *ctx = NULL;
 size_t secretlen = 0;
 unsigned char *secret = NULL;;
 ctx = EVP_PKEY_CTX_new_from_pkey(libctx, rsa_priv_key, NULL);
 if (ctx == NULL)
     /* Error */
 if (EVP_PKEY_decapsulate_init(ctx, NULL) &lt;= 0)
     /* Error */
 /* Set the mode - only 'RSASVE' is currently supported */
 if (EVP_PKEY_CTX_set_kem_op(ctx, &quot;RSASVE&quot;) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_decapsulate(ctx, NULL, &amp;secretlen, in, inlen) &lt;= 0)
     /* Error */
 secret = OPENSSL_malloc(secretlen);
 if (secret == NULL)
     /* malloc failure */
 /* Decapsulated secret data is secretlen bytes long */
 if (EVP_PKEY_decapsulate(ctx, secret, &amp;secretlen, in, inlen) &lt;= 0)
     /* Error */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new_from_pkey</b>(3), <b>EVP_PKEY_encapsulate</b>(3), <b>EVP_KEM-RSA</b>(7), <b>EVP_KEM-X25519</b>(7), <b>EVP_KEM-EC</b>(7), <b>EVP_KEM-ML-KEM-512</b>(7), <b>EVP_KEM-ML-KEM-768</b>(7), <b>EVP_KEM-ML-KEM-1024</b>(7)</p> <h2>HISTORY</h2>
<p>The functions <b>EVP_PKEY_decapsulate_init()</b> and <b>EVP_PKEY_decapsulate()</b> were added in OpenSSL 3.0.</p>
<p>The function <b>EVP_PKEY_auth_decapsulate_init()</b> was added in OpenSSL 3.2.</p>
<p>Support for <b>ML-KEM</b> was added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
