---
title: "EVP_VerifyFinal_ex(3)"
name: "evp_verifyfinal_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_verifyfinal_ex/"
description: "EVP_VerifyInit_ex, EVP_VerifyInit, EVP_VerifyUpdate, EVP_VerifyFinal_ex, EVP_VerifyFinal – EVP signature verification functions"
---

<p>EVP_VerifyInit_ex, EVP_VerifyInit, EVP_VerifyUpdate, EVP_VerifyFinal_ex, EVP_VerifyFinal – EVP signature verification functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_VerifyInit_ex(EVP_MD_CTX *ctx, const EVP_MD *type, ENGINE *impl);
 int EVP_VerifyUpdate(EVP_MD_CTX *ctx, const void *d, unsigned int cnt);
 int EVP_VerifyFinal_ex(EVP_MD_CTX *ctx, const unsigned char *sigbuf,
                        unsigned int siglen, EVP_PKEY *pkey,
                        OSSL_LIB_CTX *libctx, const char *propq);
 int EVP_VerifyFinal(EVP_MD_CTX *ctx, unsigned char *sigbuf, unsigned int siglen,
                     EVP_PKEY *pkey);
 int EVP_VerifyInit(EVP_MD_CTX *ctx, const EVP_MD *type);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP signature verification routines are a high-level interface to digital signatures.</p>
<p><b>EVP_VerifyInit_ex()</b> sets up verification context <i>ctx</i> to use digest <i>type</i>. <i>ctx</i> <b>must</b> be created by calling <b>EVP_MD_CTX_new()</b> before calling this function. <i>impl</i> <b>must</b> be NULL.</p>
<p><b>EVP_VerifyUpdate()</b> hashes <i>cnt</i> bytes of data at <i>d</i> into the verification context <i>ctx</i>. This function can be called several times on the same <i>ctx</i> to include additional data.</p>
<p><b>EVP_VerifyFinal_ex()</b> verifies the data in <i>ctx</i> using the public key <i>pkey</i> and <i>siglen</i> bytes in <i>sigbuf</i>. The library context <i>libctx</i> and property query <i>propq</i> are used when creating a context to use with the key <i>pkey</i>.</p>
<p><b>EVP_VerifyFinal()</b> is similar to <b>EVP_VerifyFinal_ex()</b> but uses default values of NULL for the library context <i>libctx</i> and the property query <i>propq</i>.</p>
<p><b>EVP_VerifyInit()</b> initializes verification context <i>ctx</i> to use the default implementation of digest <i>type</i>.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_VerifyInit_ex()</b> and <b>EVP_VerifyUpdate()</b> return 1 for success and 0 for failure.</p>
<p><b>EVP_VerifyFinal_ex()</b> and <b>EVP_VerifyFinal()</b> return 1 for a correct signature, 0 for failure and a negative value if some other error occurred.</p>
<p>The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>NOTES</h2>
<p>The <b>EVP</b> interface to digital signatures should almost always be used in preference to the low-level interfaces. This is because the code then becomes transparent to the algorithm used and much more flexible.</p>
<p>The call to <b>EVP_VerifyFinal()</b> internally finalizes a copy of the digest context. This means that calls to <b>EVP_VerifyUpdate()</b> and <b>EVP_VerifyFinal()</b> can be called later to digest and verify additional data. Applications may disable this behavior by setting the EVP_MD_CTX_FLAG_FINALISE context flag via <b>EVP_MD_CTX_set_flags</b>(3).</p>
<p>Since only a copy of the digest context is ever finalized the context must be cleaned up after use by calling <b>EVP_MD_CTX_free()</b> or a memory leak will occur.</p>
<p>Note that not all providers support continuation, in case the selected provider does not allow to duplicate contexts <b>EVP_VerifyFinal()</b> will finalize the digest context and attempting to process additional data via <b>EVP_VerifyUpdate()</b> will result in an error.</p> <h2>BUGS</h2>
<p>Older versions of this documentation wrongly stated that calls to <b>EVP_VerifyUpdate()</b> could not be made after calling <b>EVP_VerifyFinal()</b>.</p>
<p>Since the public key is passed in the call to <b>EVP_SignFinal()</b> any error relating to the private key (for example an unsuitable key and digest combination) will not be indicated until after potentially large amounts of data have been passed through <b>EVP_SignUpdate()</b>.</p>
<p>It is not possible to change the signing parameters using these function.</p>
<p>The previous two bugs are fixed in the newer EVP_DigestVerify*() function.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_SignInit</b>(3), <b>EVP_DigestInit</b>(3), <b>evp</b>(7), <b>HMAC</b>(3), <b>MD2</b>(3), <b>MD5</b>(3), <b>MDC2</b>(3), <b>RIPEMD160</b>(3), <b>SHA1</b>(3), <b>openssl-dgst</b>(1)</p> <h2>HISTORY</h2>
<p>The function <b>EVP_VerifyFinal_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
