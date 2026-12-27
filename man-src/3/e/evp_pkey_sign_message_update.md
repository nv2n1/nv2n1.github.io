---
title: "EVP_PKEY_sign_message_update(3)"
name: "evp_pkey_sign_message_update"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_sign_message_update/"
description: "EVP_PKEY_sign_init, EVP_PKEY_sign_init_ex, EVP_PKEY_sign_init_ex2, EVP_PKEY_sign, EVP_PKEY_sign_message_init, EVP_PKEY_sign_message_update, EVP_PKEY_sign_message_final – sign using a public key algorithm"
---

<p>EVP_PKEY_sign_init, EVP_PKEY_sign_init_ex, EVP_PKEY_sign_init_ex2, EVP_PKEY_sign, EVP_PKEY_sign_message_init, EVP_PKEY_sign_message_update, EVP_PKEY_sign_message_final – sign using a public key algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_sign_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_sign_init_ex(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_sign_init_ex2(EVP_PKEY_CTX *ctx, EVP_SIGNATURE *algo,
                            const OSSL_PARAM params[]);
 int EVP_PKEY_sign_message_init(EVP_PKEY_CTX *ctx, EVP_SIGNATURE *algo,
                                const OSSL_PARAM params[]);
 int EVP_PKEY_sign_message_update(EVP_PKEY_CTX *ctx,
                                  unsigned char *in, size_t inlen);
 int EVP_PKEY_sign_message_final(EVP_PKEY_CTX *ctx, unsigned char *sig,
                                 size_t *siglen, size_t sigsize);
 int EVP_PKEY_sign(EVP_PKEY_CTX *ctx,
                   unsigned char *sig, size_t *siglen,
                   const unsigned char *tbs, size_t tbslen);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_sign_init()</b> initializes a public key algorithm context <i>ctx</i> for signing using the algorithm given when the context was created using <b>EVP_PKEY_CTX_new</b>(3) or variants thereof. The algorithm is used to fetch a <b>EVP_SIGNATURE</b> method implicitly, see &quot;Implicit fetch&quot; in <b>provider</b>(7) for more information about implicit fetches.</p>
<p><b>EVP_PKEY_sign_init_ex()</b> is the same as <b>EVP_PKEY_sign_init()</b> but additionally sets the passed parameters <i>params</i> on the context before returning.</p>
<p><b>EVP_PKEY_sign_init_ex2()</b> initializes a public key algorithm context <i>ctx</i> for signing a pre-computed message digest using the algorithm given by <i>algo</i> and the key given through <b>EVP_PKEY_CTX_new</b>(3) or <b>EVP_PKEY_CTX_new_from_pkey</b>(3). A context <i>ctx</i> without a pre-loaded key cannot be used with this function. This function provides almost the same functionality as <b>EVP_PKEY_sign_init_ex()</b>, but is uniquely intended to be used with a pre-computed message digest, and allows pre-determining the exact conditions for that message digest, if a composite signature algorithm (such as RSA-SHA256) was fetched. Following a call to this function, setting parameters that modifies the digest implementation or padding is not normally supported.</p>
<p><b>EVP_PKEY_sign_message_init()</b> initializes a public key algorithm context <i>ctx</i> for signing an unlimited size message using the algorithm given by <i>algo</i> and the key given through <b>EVP_PKEY_CTX_new</b>(3) or <b>EVP_PKEY_CTX_new_from_pkey</b>(3). Passing the message is supported both in a one-shot fashion using <b>EVP_PKEY_sign()</b>, and through the combination of <b>EVP_PKEY_sign_message_update()</b> and <b>EVP_PKEY_sign_message_final()</b>. This function enables using algorithms that can process input of arbitrary length, such as ED25519, RSA-SHA256 and similar.</p>
<p><b>EVP_PKEY_sign_message_update()</b> adds <i>inlen</i> bytes from <i>in</i> to the data to be processed for signature. The signature algorithm specification and implementation determine how the input bytes are processed and if there's a limit on the total size of the input. See &quot;NOTES&quot; below for a deeper explanation.</p>
<p><b>EVP_PKEY_sign_message_final()</b> signs the processed data and places the data in <i>sig</i>, and the number of signature bytes in <i>*siglen</i>, if the number of bytes doesn't surpass the size given by <i>sigsize</i>. <i>sig</i> may be NULL, and in that case, only <i>*siglen</i> is updated with the number of signature bytes.</p>
<p><b>EVP_PKEY_sign()</b> is a one-shot function that can be used with all the init functions above. When initialization was done with <b>EVP_PKEY_sign_init()</b>, <b>EVP_PKEY_sign_init_ex()</b> or <b>EVP_PKEY_sign_init_ex2()</b>, the data specified by <i>tbs</i> and <i>tbslen</i> is signed after appropriate padding. When initialization was done with <b>EVP_PKEY_sign_message_init()</b>, the data specified by <i>tbs</i> and <i>tbslen</i> is digested by the implied message digest algorithm, and the result is signed after appropriate padding. If <i>sig</i> is NULL then the maximum size of the output buffer is written to the <i>siglen</i> parameter. If <i>sig</i> is not NULL, then before the call the <i>siglen</i> parameter should contain the length of the <i>sig</i> buffer, and if the call is successful the signature is written to <i>sig</i> and the amount of data written to <i>siglen</i>.</p> <h2>NOTES</h2> <h3>General</h3>
<p>Some signature implementations only accumulate the input data and do no further processing before signing it (they expect the input to be a digest), while others compress the data, typically by internally producing a digest, and signing the result. Some of them support both modes of operation at the same time. The caller is expected to know how the chosen algorithm is supposed to behave and under what conditions.</p>
<p>For example, an RSA implementation can be expected to only expect a message digest as input, while ED25519 can be expected to process the input with a hash, i.e. to produce the message digest internally, and while RSA-SHA256 can be expected to handle either mode of operation, depending on if the operation was initialized with <b>EVP_PKEY_sign_init_ex2()</b> or with <b>EVP_PKEY_sign_message_init()</b>.</p>
<p>Similarly, an RSA implementation usually expects additional details to be set, like the message digest algorithm that the input is supposed to be digested with, as well as the padding mode (see <b>EVP_PKEY_CTX_set_signature_md</b>(3) and <b>EVP_PKEY_CTX_set_rsa_padding</b>(3) and similar others), while an RSA-SHA256 implementation usually has these details pre-set and immutable.</p>
<p>The functions described here can't be used to combine separate algorithms. In particular, neither <b>EVP_PKEY_CTX_set_signature_md</b>(3) nor the <b>OSSL_PARAM</b> parameter &quot;digest&quot; (<b>OSSL_SIGNATURE_PARAM_DIGEST</b>) can be used to combine a signature algorithm with a hash algorithm to process the input. In other words, it's not possible to specify a <i>ctx</i> pre-loaded with an RSA pkey, or an <i>algo</i> that fetched &quot;RSA&quot; and try to specify SHA256 separately to get the functionality of RSA-SHA256. If combining algorithms in that manner is desired, please use <b>EVP_DigestSignInit</b>(3) and associated functions.</p> <h3>Performing multiple signatures</h3>
<p>When initialized using <b>EVP_PKEY_sign_init_ex()</b> or <b>EVP_PKEY_sign_init_ex2()</b>, <b>EVP_PKEY_sign()</b> can be called more than once on the same context to have several one-shot operations performed using the same parameters.</p>
<p>When initialized using <b>EVP_PKEY_sign_message_init()</b>, it's not possible to call <b>EVP_PKEY_sign()</b> multiple times.</p> <h2>RETURN VALUES</h2>
<p>All functions return 1 for success and 0 or a negative value for failure.</p>
<p>In particular, <b>EVP_PKEY_sign_init()</b> and its other variants may return -2 to indicate that the operation is not supported by the public key algorithm.</p> <h2>EXAMPLES</h2> <h3>RSA with PKCS#1 padding for SHA256</h3>
<p>Sign data using RSA with PKCS#1 padding and a SHA256 digest as input:</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 /* md is a SHA-256 digest in this example. */
 unsigned char *md, *sig;
 size_t mdlen = 32, siglen;
 EVP_PKEY *signing_key;
 /*
  * NB: assumes signing_key and md are set up before the next
  * step. signing_key must be an RSA private key and md must
  * point to the SHA-256 digest to be signed.
  */
 ctx = EVP_PKEY_CTX_new(signing_key, NULL);
 if (ctx == NULL)
     /* Error occurred */
 if (EVP_PKEY_sign_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_PKCS1_PADDING) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_signature_md(ctx, EVP_sha256()) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_sign(ctx, NULL, &amp;siglen, md, mdlen) &lt;= 0)
     /* Error */
 sig = OPENSSL_malloc(siglen);
 if (sig == NULL)
     /* malloc failure */
 if (EVP_PKEY_sign(ctx, sig, &amp;siglen, md, mdlen) &lt;= 0)
     /* Error */
 /* Signature is siglen bytes written to buffer sig */
</pre> <h3>RSA-SHA256 with a pre-computed digest</h3>
<p>Sign a digest with RSA-SHA256 using one-shot functions. To be noted is that RSA-SHA256 is assumed to be an implementation of &quot;sha256WithRSAEncryption&quot;, for which the padding is pre-determined to be <b>RSA_PKCS1_PADDING</b>, and the input digest is assumed to have been computed using SHA256.</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 /* md is a SHA-256 digest in this example. */
 unsigned char *md, *sig;
 size_t mdlen = 32, siglen;
 EVP_PKEY *signing_key;
 /*
  * NB: assumes signing_key and md are set up before the next
  * step. signing_key must be an RSA private key and md must
  * point to the SHA-256 digest to be signed.
  */
 ctx = EVP_PKEY_CTX_new(signing_key, NULL);
 alg = EVP_SIGNATURE_fetch(NULL, &quot;RSA-SHA256&quot;, NULL);
 if (ctx == NULL)
     /* Error occurred */
 if (EVP_PKEY_sign_init_ex2(ctx, alg, NULL) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_sign(ctx, NULL, &amp;siglen, md, mdlen) &lt;= 0)
     /* Error */
 sig = OPENSSL_malloc(siglen);
 if (sig == NULL)
     /* malloc failure */
 if (EVP_PKEY_sign(ctx, sig, &amp;siglen, md, mdlen) &lt;= 0)
     /* Error */
 /* Signature is siglen bytes written to buffer sig */
</pre> <h3>RSA-SHA256, one-shot</h3>
<p>Sign a document with RSA-SHA256 using one-shot functions. To be noted is that RSA-SHA256 is assumed to be an implementation of &quot;sha256WithRSAEncryption&quot;, for which the padding is pre-determined to be <b>RSA_PKCS1_PADDING</b>.</p>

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
 if (EVP_PKEY_sign_message_init(ctx, alg, NULL) &lt;= 0)
     /* Error */
 /* Determine sig buffer length */
 if (EVP_PKEY_sign(ctx, NULL, &amp;siglen, in, inlen) &lt;= 0)
     /* Error */
 sig = OPENSSL_malloc(siglen);
 if (sig == NULL)
     /* malloc failure */
 if (EVP_PKEY_sign(ctx, sig, &amp;siglen, in, inlen) &lt;= 0)
     /* Error */
 /* Signature is siglen bytes written to buffer sig */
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
 if (EVP_PKEY_sign_message_init(ctx, alg, NULL) &lt;= 0)
     /* Error */
 while (inlen &gt; 0) {
     if (EVP_PKEY_sign_message_update(ctx, in, inlen)) &lt;= 0)
         /* Error */
     if (inlen &gt; 256) {
         inlen -= 256;
         in += 256;
     } else {
         inlen = 0;
     }
 }
 /* Determine sig buffer length */
 if (EVP_PKEY_sign_message_final(ctx, NULL, &amp;siglen) &lt;= 0)
     /* Error */
 sig = OPENSSL_malloc(siglen);
 if (sig == NULL)
     /* malloc failure */
 if (EVP_PKEY_sign_message_final(ctx, sig, &amp;siglen) &lt;= 0)
     /* Error */
 /* Signature is siglen bytes written to buffer sig */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_CTX_ctrl</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_verify_recover</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_sign_init()</b> and <b>EVP_PKEY_sign()</b> functions were added in OpenSSL 1.0.0.</p>
<p>The <b>EVP_PKEY_sign_init_ex()</b> function was added in OpenSSL 3.0.</p>
<p>The <b>EVP_PKEY_sign_init_ex2()</b>, <b>EVP_PKEY_sign_message_init()</b>, <b>EVP_PKEY_sign_message_update()</b> and <b>EVP_PKEY_sign_message_final()</b> functions where added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
