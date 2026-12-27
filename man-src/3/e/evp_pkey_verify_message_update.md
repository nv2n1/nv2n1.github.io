---
title: "EVP_PKEY_verify_message_update(3)"
name: "evp_pkey_verify_message_update"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_verify_message_update/"
description: "EVP_PKEY_verify_init, EVP_PKEY_verify_init_ex, EVP_PKEY_verify_init_ex2, EVP_PKEY_verify, EVP_PKEY_verify_message_init, EVP_PKEY_verify_message_update, EVP_PKEY_verify_message_final, EVP_PKEY_CTX_set_signature – signature verification using a public key algorithm"
---

<p>EVP_PKEY_verify_init, EVP_PKEY_verify_init_ex, EVP_PKEY_verify_init_ex2, EVP_PKEY_verify, EVP_PKEY_verify_message_init, EVP_PKEY_verify_message_update, EVP_PKEY_verify_message_final, EVP_PKEY_CTX_set_signature - signature verification using a public key algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_verify_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_verify_init_ex(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_verify_init_ex2(EVP_PKEY_CTX *ctx, EVP_SIGNATURE *algo,
                              const OSSL_PARAM params[]);
 int EVP_PKEY_verify_message_init(EVP_PKEY_CTX *ctx, EVP_SIGNATURE *algo,
                                  const OSSL_PARAM params[]);
 int EVP_PKEY_CTX_set_signature(EVP_PKEY_CTX *pctx,
                                const unsigned char *sig, size_t siglen);
 int EVP_PKEY_verify_message_update(EVP_PKEY_CTX *ctx,
                                    unsigned char *in, size_t inlen);
 int EVP_PKEY_verify_message_final(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_verify(EVP_PKEY_CTX *ctx,
                     const unsigned char *sig, size_t siglen,
                     const unsigned char *tbs, size_t tbslen);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_verify_init()</b> initializes a public key algorithm context <i>ctx</i> for verification using the algorithm given when the context was created using <b>EVP_PKEY_CTX_new</b>(3) or variants thereof. The algorithm is used to fetch a <b>EVP_SIGNATURE</b> method implicitly, see &quot;Implicit fetch&quot; in <b>provider</b>(7) for more information about implicit fetches.</p>
<p><b>EVP_PKEY_verify_init_ex()</b> is the same as <b>EVP_PKEY_verify_init()</b> but additionally sets the passed parameters <i>params</i> on the context before returning.</p>
<p><b>EVP_PKEY_verify_init_ex2()</b> is the same as <b>EVP_PKEY_verify_init_ex()</b>, but works with an explicitly fetched <b>EVP_SIGNATURE</b> <i>algo</i>. A context <i>ctx</i> without a pre-loaded key cannot be used with this function. Depending on what algorithm was fetched, certain details revolving around the treatment of the input to <b>EVP_PKEY_verify()</b> may be pre-determined, and in that case, those details may normally not be changed. See &quot;NOTES&quot; below for a deeper explanation.</p>
<p><b>EVP_PKEY_verify_message_init()</b> initializes a public key algorithm context <i>ctx</i> for verifying an unlimited size message using the algorithm given by <i>algo</i> and the key given through <b>EVP_PKEY_CTX_new</b>(3) or <b>EVP_PKEY_CTX_new_from_pkey</b>(3). Passing the message is supported both in a one-shot fashion using <b>EVP_PKEY_verify()</b>, and through the combination of <b>EVP_PKEY_verify_message_update()</b> and <b>EVP_PKEY_verify_message_final()</b>. This function enables using algorithms that can process input of arbitrary length, such as ED25519, RSA-SHA256 and similar.</p>
<p><b>EVP_PKEY_CTX_set_signature()</b> specifies the <i>siglen</i> bytes long signature <i>sig</i> to be verified against by <b>EVP_PKEY_verify_message_final()</b>. It <i>must</i> be used together with <b>EVP_PKEY_verify_message_update()</b> and <b>EVP_PKEY_verify_message_final()</b>. See &quot;NOTES&quot; below for a deeper explanation.</p>
<p><b>EVP_PKEY_verify_message_update()</b> adds <i>inlen</i> bytes from <i>in</i> to the data to be processed for verification. The signature algorithm specification and implementation determine how the input bytes are processed and if there's a limit on the total size of the input. See &quot;NOTES&quot; below for a deeper explanation.</p>
<p><b>EVP_PKEY_verify_message_final()</b> verifies the processed data, given only <i>ctx</i>. The signature to verify against must have been given with <b>EVP_PKEY_CTX_set_signature()</b>.</p>
<p><b>EVP_PKEY_verify()</b> is a one-shot function that performs the same thing as <b>EVP_PKEY_CTX_set_signature()</b> call with <i>sig</i> and <i>siglen</i> as parameters, followed by a single <b>EVP_PKEY_verify_message_update()</b> call with <i>tbs</i> and <i>tbslen</i>, followed by <b>EVP_PKEY_verify_message_final()</b> call.</p> <h2>NOTES</h2> <h3>General</h3>
<p>Some signature implementations only accumulate the input data and do no further processing before verifying it (they expect the input to be a digest), while others compress the data, typically by internally producing a digest, and signing the result, which is then verified against a given signature. Some of them support both modes of operation at the same time. The caller is expected to know how the chosen algorithm is supposed to behave and under what conditions.</p>
<p>For example, an RSA implementation can be expected to only expect a digest as input, while ED25519 can be expected to process the input with a hash, i.e. to produce the digest internally, and while RSA-SHA256 can be expected to handle either mode of operation, depending on if the operation was initialized with <b>EVP_PKEY_verify_init_ex2()</b> or with <b>EVP_PKEY_verify_message_init()</b>.</p>
<p>Similarly, an RSA implementation usually expects additional details to be set, like the message digest algorithm that the input is supposed to be digested with, as well as the padding mode (see <b>EVP_PKEY_CTX_set_signature_md</b>(3) and <b>EVP_PKEY_CTX_set_rsa_padding</b>(3) and similar others), while an RSA-SHA256 implementation usually has these details pre-set and immutable.</p>
<p>The functions described here can't be used to combine separate algorithms. In particular, neither <b>EVP_PKEY_CTX_set_signature_md</b>(3) nor the <b>OSSL_PARAM</b> parameter &quot;digest&quot; (<b>OSSL_SIGNATURE_PARAM_DIGEST</b>) can be used to combine a signature algorithm with a hash algorithm to process the input. In other words, it's not possible to specify a <i>ctx</i> pre-loaded with an RSA pkey, or an <i>algo</i> that fetched &quot;RSA&quot; and try to specify SHA256 separately to get the functionality of RSA-SHA256. If combining algorithms in that manner is desired, please use <b>EVP_DigestVerifyInit</b>(3) and associated functions, or <b>EVP_VerifyInit</b>(3) and associated functions.</p> <h3>Performing multiple verifications</h3>
<p>When initialized using <b>EVP_PKEY_verify_init_ex()</b> or <b>EVP_PKEY_verify_init_ex2()</b>, <b>EVP_PKEY_verify()</b> can be called more than once on the same context to have several one-shot operations performed using the same parameters.</p>
<p>When initialized using <b>EVP_PKEY_verify_message_init()</b>, it's not possible to call <b>EVP_PKEY_verify()</b> multiple times.</p> <h3>On <b>EVP_PKEY_CTX_set_signature()</b></h3>
<p>Some signature algorithms (such as LMS) require the signature verification data be specified before verifying the message. Other algorithms allow the signature to be specified late. To allow either way (which may depend on the application's flow of input), the signature to be verified against <i>must</i> be specified using this function when using <b>EVP_PKEY_verify_message_update()</b> and <b>EVP_PKEY_verify_message_final()</b> to perform the verification.</p> <h2>RETURN VALUES</h2>
<p>All functions return 1 for success and 0 or a negative value for failure. However, unlike other functions, the return value 0 from <b>EVP_PKEY_verify()</b>, <b>EVP_PKEY_verify_recover()</b> and <b>EVP_PKEY_verify_message_final()</b> only indicates that the signature did not verify successfully (that is tbs did not match the original data or the signature was of invalid form) it is not an indication of a more serious error.</p>
<p>A negative value indicates an error other that signature verification failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2> <h3>RSA with PKCS#1 padding for SHA256</h3>
<p>Verify signature using PKCS#1 padding and a SHA256 digest as input:</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 unsigned char *md, *sig;
 size_t mdlen, siglen;
 EVP_PKEY *verify_key;
 /*
  * NB: assumes verify_key, sig, siglen md and mdlen are already set up
  * and that verify_key is an RSA public key
  */
 ctx = EVP_PKEY_CTX_new(verify_key, NULL);
 if (ctx == NULL)
     /* Error occurred */
 if (EVP_PKEY_verify_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_PKCS1_PADDING) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_signature_md(ctx, EVP_sha256()) &lt;= 0)
     /* Error */
 /* Perform operation */
 ret = EVP_PKEY_verify(ctx, sig, siglen, md, mdlen);
 /*
  * ret == 1 indicates success, 0 verify failure and &lt; 0 for some
  * other error.
  */
</pre> <h3>RSA-SHA256 with a pre-computed digest</h3>
<p>Verify a digest with RSA-SHA256 using one-shot functions. To be noted is that RSA-SHA256 is assumed to be an implementation of &quot;sha256WithRSAEncryption&quot;, for which the padding is pre-determined to be <b>RSA_PKCS1_PADDING</b>, and the input digest is assumed to have been computed using SHA256.</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 /* md is a SHA-256 digest in this example. */
 unsigned char *md, *sig;
 size_t mdlen = 32, siglen;
 EVP_PKEY *signing_key;
 /*
  * NB: assumes verify_key, sig, siglen, md and mdlen are already set up
  * and that verify_key is an RSA public key
  */
 ctx = EVP_PKEY_CTX_new(signing_key, NULL);
 alg = EVP_SIGNATURE_fetch(NULL, &quot;RSA-SHA256&quot;, NULL);
 if (ctx == NULL)
     /* Error occurred */
 if (EVP_PKEY_verify_init_ex2(ctx, alg, NULL) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_verify(ctx, sig, siglen, md, mdlen) &lt;= 0)
     /* Error or signature doesn't verify */
 /* Perform operation */
 ret = EVP_PKEY_verify(ctx, sig, siglen, md, mdlen);
 /*
  * ret == 1 indicates success, 0 verify failure and &lt; 0 for some
  * other error.
  */
</pre> <h3>RSA-SHA256, one-shot</h3>
<p>Verify a document with RSA-SHA256 using one-shot functions. To be noted is that RSA-SHA256 is assumed to be an implementation of &quot;sha256WithRSAEncryption&quot;, for which the padding is pre-determined to be <b>RSA_PKCS1_PADDING</b>.</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 /* in the input in this example. */
 unsigned char *in, *sig;
 /* inlen is the length of the input in this example. */
 size_t inlen, siglen;
 EVP_PKEY *signing_key;
 EVP_SIGNATURE *alg;
 /*
  * NB: assumes signing_key, in and inlen are set up before
  * the next step. signing_key must be an RSA private key,
  * in must point to data to be digested and signed, and
  * inlen must be the size of the data in bytes.
  */
 ctx = EVP_PKEY_CTX_new(signing_key, NULL);
 alg = EVP_SIGNATURE_fetch(NULL, &quot;RSA-SHA256&quot;, NULL);
 if (ctx == NULL || alg == NULL)
     /* Error occurred */
 if (EVP_PKEY_verify_message_init(ctx, alg, NULL) &lt;= 0)
     /* Error */
 /* Perform operation */
 ret = EVP_PKEY_verify(ctx, sig, siglen, in, inlen);
 /*
  * ret == 1 indicates success, 0 verify failure and &lt; 0 for some
  * other error.
  */
</pre> <h3>RSA-SHA256, using update and final</h3>
<p>This is the same as the previous example, but allowing stream-like functionality.</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 /* in is the input in this example. */
 unsigned char *in, *sig;
 /* inlen is the length of the input in this example. */
 size_t inlen, siglen;
 EVP_PKEY *signing_key;
 EVP_SIGNATURE *alg;
 /*
  * NB: assumes signing_key, in and inlen are set up before
  * the next step. signing_key must be an RSA private key,
  * in must point to data to be digested and signed, and
  * inlen must be the size of the data in bytes.
  */
 ctx = EVP_PKEY_CTX_new(signing_key, NULL);
 alg = EVP_SIGNATURE_fetch(NULL, &quot;RSA-SHA256&quot;, NULL);
 if (ctx == NULL || alg == NULL)
     /* Error occurred */
 if (EVP_PKEY_verify_message_init(ctx, alg, NULL) &lt;= 0)
     /* Error */
 /* We have the signature, specify it early */
 EVP_PKEY_CTX_set_signature(ctx, sig, siglen);
 /* Perform operation */
 while (inlen &gt; 0) {
     if (EVP_PKEY_verify_message_update(ctx, in, inlen)) &lt;= 0)
         /* Error */
     if (inlen &gt; 256) {
         inlen -= 256;
         in += 256;
     } else {
         inlen = 0;
     }
 }
 ret = EVP_PKEY_verify_message_final(ctx);
 /*
  * ret == 1 indicates success, 0 verify failure and &lt; 0 for some
  * other error.
  */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify_recover</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_verify_init()</b> and <b>EVP_PKEY_verify()</b> functions were added in OpenSSL 1.0.0.</p>
<p>The <b>EVP_PKEY_verify_init_ex()</b> function was added in OpenSSL 3.0.</p>
<p>The <b>EVP_PKEY_verify_init_ex2()</b>, <b>EVP_PKEY_verify_message_init()</b>, <b>EVP_PKEY_verify_message_update()</b>, <b>EVP_PKEY_verify_message_final()</b> and <b>EVP_PKEY_CTX_set_signature()</b> functions where added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
