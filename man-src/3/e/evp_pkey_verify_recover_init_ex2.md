---
title: "EVP_PKEY_verify_recover_init_ex2(3)"
name: "evp_pkey_verify_recover_init_ex2"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_verify_recover_init_ex2/"
description: "EVP_PKEY_verify_recover_init, EVP_PKEY_verify_recover_init_ex, EVP_PKEY_verify_recover_init_ex2, EVP_PKEY_verify_recover – recover signature using a public key algorithm"
---

<p>EVP_PKEY_verify_recover_init, EVP_PKEY_verify_recover_init_ex, EVP_PKEY_verify_recover_init_ex2, EVP_PKEY_verify_recover – recover signature using a public key algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_verify_recover_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_verify_recover_init_ex(EVP_PKEY_CTX *ctx,
                                     const OSSL_PARAM params[]);
 int EVP_PKEY_verify_recover_init_ex2(EVP_PKEY_CTX *ctx, EVP_SIGNATURE *algo,
                                      const OSSL_PARAM params[]);
 int EVP_PKEY_verify_recover(EVP_PKEY_CTX *ctx,
                             unsigned char *rout, size_t *routlen,
                             const unsigned char *sig, size_t siglen);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_verify_recover_init()</b> initializes a public key algorithm context <i>ctx</i> for a verify-recover operation using the algorithm given when the context was created using <b>EVP_PKEY_CTX_new</b>(3) or variants thereof. The algorithm is used to fetch a <b>EVP_SIGNATURE</b> method implicitly, see &quot;Implicit fetch&quot; in <b>provider</b>(7) for more information about implicit fetches.</p>
<p><b>EVP_PKEY_verify_recover_init_ex()</b> is the same as <b>EVP_PKEY_verify_recover_init()</b> but additionally sets the passed parameters <i>params</i> on the context before returning.</p>
<p><b>EVP_PKEY_verify_recover_init_ex2()</b> is the same as <b>EVP_PKEY_verify_recover_init_ex()</b>, but works with an explicitly fetched <b>EVP_SIGNATURE</b> <i>algo</i>. A context <i>ctx</i> without a pre-loaded key cannot be used with this function. Depending on what algorithm was fetched, certain details revolving around the treatment of the input to <b>EVP_PKEY_verify_recover()</b> may be pre-determined, and in that case, those details may normally not be changed. See &quot;NOTES&quot; below for a deeper explanation.</p>
<p>The <b>EVP_PKEY_verify_recover()</b> function recovers signed data using <i>ctx</i>. The signature is specified using the <i>sig</i> and <i>siglen</i> parameters. If <i>rout</i> is NULL then the maximum size of the output buffer is written to the <i>routlen</i> parameter. If <i>rout</i> is not NULL then before the call the <i>routlen</i> parameter should contain the length of the <i>rout</i> buffer, if the call is successful recovered data is written to <i>rout</i> and the amount of data written to <i>routlen</i>.</p> <h2>NOTES</h2>
<p>Normally an application is only interested in whether a signature verification operation is successful in those cases the <b>EVP_verify()</b> function should be used.</p>
<p>Sometimes however it is useful to obtain the data originally signed using a signing operation. Only certain public key algorithms can recover a signature in this way (for example RSA in PKCS padding mode).</p>
<p>After the call to <b>EVP_PKEY_verify_recover_init()</b> algorithm specific control operations can be performed to set any appropriate parameters for the operation.</p>
<p>After the call to <b>EVP_PKEY_verify_recover_init_ex2()</b>, algorithm specific control operations may not be needed if the chosen algorithm implies that those controls pre-set (and immutable).</p>
<p>The function <b>EVP_PKEY_verify_recover()</b> can be called more than once on the same context if several operations are performed using the same parameters.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_verify_recover_init()</b> and <b>EVP_PKEY_verify_recover()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2>
<p>Recover digest originally signed using PKCS#1 and SHA256 digest:</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 unsigned char *rout, *sig;
 size_t routlen, siglen;
 EVP_PKEY *verify_key;
 /*
  * NB: assumes verify_key, sig and siglen are already set up
  * and that verify_key is an RSA public key
  */
 ctx = EVP_PKEY_CTX_new(verify_key, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_verify_recover_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_PKCS1_PADDING) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_signature_md(ctx, EVP_sha256()) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_verify_recover(ctx, NULL, &amp;routlen, sig, siglen) &lt;= 0)
     /* Error */
 rout = OPENSSL_malloc(routlen);
 if (!rout)
     /* malloc failure */
 if (EVP_PKEY_verify_recover(ctx, rout, &amp;routlen, sig, siglen) &lt;= 0)
     /* Error */
 /* Recovered data is routlen bytes written to buffer rout */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_verify_recover_init()</b> and <b>EVP_PKEY_verify_recover()</b> functions were added in OpenSSL 1.0.0.</p>
<p>The <b>EVP_PKEY_verify_recover_init_ex()</b> function was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
