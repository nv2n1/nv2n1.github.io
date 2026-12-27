---
title: "EVP_PKEY_auth_encapsulate_init(3)"
name: "evp_pkey_auth_encapsulate_init"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_auth_encapsulate_init/"
description: "EVP_PKEY_encapsulate_init, EVP_PKEY_auth_encapsulate_init, EVP_PKEY_encapsulate – Key encapsulation using a KEM algorithm with a public key"
---

<p>EVP_PKEY_encapsulate_init, EVP_PKEY_auth_encapsulate_init, EVP_PKEY_encapsulate – Key encapsulation using a KEM algorithm with a public key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_encapsulate_init(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_auth_encapsulate_init(EVP_PKEY_CTX *ctx, EVP_PKEY *authpriv,
                                   const OSSL_PARAM params[]);
 int EVP_PKEY_encapsulate(EVP_PKEY_CTX *ctx,
                          unsigned char *wrappedkey, size_t *wrappedkeylen,
                          unsigned char *genkey, size_t *genkeylen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_encapsulate_init()</b> function initializes a public key algorithm context <i>ctx</i> for an encapsulation operation and then sets the <i>params</i> on the context in the same way as calling <b>EVP_PKEY_CTX_set_params</b>(3). Note that <i>ctx</i> is usually is produced using <b>EVP_PKEY_CTX_new_from_pkey</b>(3), specifying the public key to use.</p>
<p>The <b>EVP_PKEY_auth_encapsulate_init()</b> function is similar to <b>EVP_PKEY_encapsulate_init()</b> but also passes an <i>authpriv</i> authentication private key that is used during encapsulation.</p>
<p>The <b>EVP_PKEY_encapsulate()</b> function performs a public key encapsulation operation using <i>ctx</i>. The shared secret written to <i>genkey</i> can be used as an input for key derivation, typically for various symmetric algorithms. Its size is written to <i>genkeylen</i>, which must be initialised to the size of the provided buffer.</p>
<p>The ciphertext written to <i>wrappedkey</i> is an encapsulated form, which is expected to be only usable by the holder of the private key corresponding to the public key associated with <i>ctx</i>. This ciphertext is then communicated to the private-key holder, who can use <b>EVP_PKEY_decapsulate</b>(3) to securely recover the same shared secret.</p>
<p>If <i>wrappedkey</i> is NULL then the maximum size of the output buffer is written to the <i>*wrappedkeylen</i> parameter unless <i>wrappedkeylen</i> is NULL and the maximum size of the generated key buffer is written to <i>*genkeylen</i> unless <i>genkeylen</i> is NULL.</p>
<p>If <i>wrappedkey</i> is not NULL and the call is successful then the generated shared secret is written to <i>genkey</i> and its size is written to <i>*genkeylen</i> (which must be non-NULL). The encapsulated ciphertext is written to <i>wrappedkey</i> and its size is written to <i>*wrappedkeylen</i> (must also be non-NULL), The value pointed to by <i>wrappedlen</i> initially hold the size of the <i>unwrapped</i> buffer so that its size can be validated by the call, ensuring it is large enough to hold the result written to <i>wrapped</i>.</p>
<p>Absent detailed prior knowledge of the internals of the specific KEM algorithm, callers SHOULD NOT assume that the returned shared secret and ciphertext are necessarily of the maximum possible length. The lengths returned via <i>*wrappedkeylen</i> and <i>*genkeylen</i> SHOULD be used to determine the actual lengths of the outputs.</p> <h2>NOTES</h2>
<p>After the call to <b>EVP_PKEY_encapsulate_init()</b>, algorithm-specific parameters for the operation may be set or modified using <b>EVP_PKEY_CTX_set_params</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_encapsulate_init()</b>, <b>EVP_PKEY_auth_encapsulate_init()</b> and <b>EVP_PKEY_encapsulate()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2>
<p>Encapsulate an RSASVE key (for RSA keys).</p>

<pre> #include &lt;openssl/evp.h&gt;
 /*
  * NB: assumes rsa_pub_key is an public key of another party.
  */
 EVP_PKEY_CTX *ctx = NULL;
 size_t secretlen = 0, outlen = 0;
 unsigned char *out = NULL, *secret = NULL;
 ctx = EVP_PKEY_CTX_new_from_pkey(libctx, rsa_pub_key, NULL);
 if (ctx == NULL)
     /* Error */
 if (EVP_PKEY_encapsulate_init(ctx, NULL) &lt;= 0)
     /* Error */
 /* Set the mode - only 'RSASVE' is currently supported */
  if (EVP_PKEY_CTX_set_kem_op(ctx, &quot;RSASVE&quot;) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_encapsulate(ctx, NULL, &amp;outlen, NULL, &amp;secretlen) &lt;= 0)
     /* Error */
 out = OPENSSL_malloc(outlen);
 secret = OPENSSL_malloc(secretlen);
 if (out == NULL || secret == NULL)
     /* malloc failure */
 /*
  * The generated 'secret' can be used as key material.
  * The encapsulated 'out' can be sent to another party who can
  * decapsulate it using their private key to retrieve the 'secret'.
  */
 if (EVP_PKEY_encapsulate(ctx, out, &amp;outlen, secret, &amp;secretlen) &lt;= 0)
     /* Error */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new_from_pkey</b>(3), <b>EVP_PKEY_decapsulate</b>(3), <b>EVP_KEM-RSA</b>(7), <b>EVP_KEM-X25519</b>(7), <b>EVP_KEM-EC</b>(7), <b>EVP_KEM-ML-KEM-512</b>(7), <b>EVP_KEM-ML-KEM-768</b>(7), <b>EVP_KEM-ML-KEM-1024</b>(7)</p> <h2>HISTORY</h2>
<p>The functions <b>EVP_PKEY_encapsulate_init()</b> and <b>EVP_PKEY_encapsulate()</b> were added in OpenSSL 3.0. The function <b>EVP_PKEY_auth_encapsulate_init()</b> was added in OpenSSL 3.2.</p>
<p>Support for <b>ML-KEM</b> was added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
