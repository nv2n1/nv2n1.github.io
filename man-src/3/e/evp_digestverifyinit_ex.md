---
title: "EVP_DigestVerifyInit_ex(3)"
name: "evp_digestverifyinit_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_digestverifyinit_ex/"
description: "EVP_DigestVerifyInit_ex, EVP_DigestVerifyInit, EVP_DigestVerifyUpdate, EVP_DigestVerifyFinal, EVP_DigestVerify – EVP signature verification functions"
---

<p>EVP_DigestVerifyInit_ex, EVP_DigestVerifyInit, EVP_DigestVerifyUpdate, EVP_DigestVerifyFinal, EVP_DigestVerify – EVP signature verification functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_DigestVerifyInit_ex(EVP_MD_CTX *ctx, EVP_PKEY_CTX **pctx,
                             const char *mdname, OSSL_LIB_CTX *libctx,
                             const char *props, EVP_PKEY *pkey,
                             const OSSL_PARAM params[]);
 int EVP_DigestVerifyInit(EVP_MD_CTX *ctx, EVP_PKEY_CTX **pctx,
                          const EVP_MD *type, ENGINE *e, EVP_PKEY *pkey);
 int EVP_DigestVerifyUpdate(EVP_MD_CTX *ctx, const void *d, size_t cnt);
 int EVP_DigestVerifyFinal(EVP_MD_CTX *ctx, const unsigned char *sig,
                           size_t siglen);
 int EVP_DigestVerify(EVP_MD_CTX *ctx, const unsigned char *sig,
                      size_t siglen, const unsigned char *tbs, size_t tbslen);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP signature routines are a high-level interface to digital signatures. Input data is digested first before the signature verification takes place.</p>
<p><b>EVP_DigestVerifyInit_ex()</b> sets up verification context <b>ctx</b> to use a digest with the name <b>mdname</b> and public key <b>pkey</b>. The name of the digest to be used is passed to the provider of the signature algorithm in use. How that provider interprets the digest name is provider specific. The provider may implement that digest directly itself or it may (optionally) choose to fetch it (which could result in a digest from a different provider being selected). If the provider supports fetching the digest then it may use the <b>props</b> argument for the properties to be used during the fetch. Finally, the passed parameters <i>params</i>, if not NULL, are set on the context before returning.</p>
<p>The <i>pkey</i> algorithm is used to fetch a <b>EVP_SIGNATURE</b> method implicitly, to be used for the actual signing. See &quot;Implicit fetch&quot; in <b>provider</b>(7) for more information about implicit fetches.</p>
<p>The OpenSSL default and legacy providers support fetching digests and can fetch those digests from any available provider. The OpenSSL FIPS provider also supports fetching digests but will only fetch digests that are themselves implemented inside the FIPS provider.</p>
<p><b>ctx</b> must be created with <b>EVP_MD_CTX_new()</b> before calling this function. If <b>pctx</b> is not NULL, the EVP_PKEY_CTX of the verification operation will be written to <b>*pctx</b>: this can be used to set alternative verification options. Note that any existing value in <b>*pctx</b> is overwritten. The EVP_PKEY_CTX value returned must not be freed directly by the application if <b>ctx</b> is not assigned an EVP_PKEY_CTX value before being passed to <b>EVP_DigestVerifyInit_ex()</b> (which means the EVP_PKEY_CTX is created inside <b>EVP_DigestVerifyInit_ex()</b> and it will be freed automatically when the EVP_MD_CTX is freed). If the EVP_PKEY_CTX to be used is created by EVP_DigestVerifyInit_ex then it will use the <b>OSSL_LIB_CTX</b> specified in <i>libctx</i> and the property query string specified in <i>props</i>.</p>
<p>No <b>EVP_PKEY_CTX</b> will be created by <b>EVP_DigestVerifyInit_ex()</b> if the passed <b>ctx</b> has already been assigned one via <b>EVP_MD_CTX_set_pkey_ctx</b>(3). See also <b>SM2</b>(7).</p>
<p>Not all digests can be used for all key types. The following combinations apply.</p>
<dl> 
<dt>DSA</dt> 
<dd>Supports SHA1, SHA224, SHA256, SHA384 and SHA512</dd> 
<dt>ECDSA</dt> 
<dd>Supports SHA1, SHA224, SHA256, SHA384, SHA512 and SM3</dd> 
<dt>RSA with no padding</dt> 
<dd>Supports no digests (the digest <b>type</b> must be NULL)</dd> 
<dt>RSA with X931 padding</dt> 
<dd>Supports SHA1, SHA256, SHA384 and SHA512</dd> 
<dt>All other RSA padding types</dt> 
<dd>Support SHA1, SHA224, SHA256, SHA384, SHA512, MD5, MD5_SHA1, MD2, MD4, MDC2, SHA3-224, SHA3-256, SHA3-384, SHA3-512</dd> 
<dt>Ed25519 and Ed448</dt> 
<dd>Support no digests (the digest <b>type</b> must be NULL)</dd> 
<dt>HMAC</dt> 
<dd>Supports any digest</dd> 
<dt>CMAC, Poly1305 and Siphash</dt> 
<dd>Will ignore any digest provided.</dd>
</dl>
<p>If RSA-PSS is used and restrictions apply then the digest must match.</p>
<p><b>EVP_DigestVerifyInit()</b> works in the same way as <b>EVP_DigestVerifyInit_ex()</b> except that the <b>mdname</b> parameter will be inferred from the supplied digest <b>type</b>, and <b>props</b> will be NULL. <b>e</b> <b>must</b> be NULL.</p>
<p><b>EVP_DigestVerifyUpdate()</b> hashes <b>cnt</b> bytes of data at <b>d</b> into the verification context <b>ctx</b>. This function can be called several times on the same <b>ctx</b> to include additional data.</p>
<p><b>EVP_DigestVerifyFinal()</b> verifies the data in <b>ctx</b> against the signature in <b>sig</b> of length <b>siglen</b>.</p>
<p><b>EVP_DigestVerify()</b> verifies <b>tbslen</b> bytes at <b>tbs</b> against the signature in <b>sig</b> of length <b>siglen</b>.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_DigestVerifyInit()</b> and <b>EVP_DigestVerifyUpdate()</b> return 1 for success and 0 for failure.</p>
<p><b>EVP_DigestVerifyFinal()</b> and <b>EVP_DigestVerify()</b> return 1 for success; any other value indicates failure. A return value of zero indicates that the signature did not verify successfully (that is, <b>tbs</b> did not match the original data or the signature had an invalid form), while other values indicate a more serious error (and sometimes also indicate an invalid signature form).</p>
<p>The error codes can be obtained from <b>ERR_get_error</b>(3).</p> <h2>NOTES</h2>
<p>The <b>EVP</b> interface to digital signatures should almost always be used in preference to the low-level interfaces. This is because the code then becomes transparent to the algorithm used and much more flexible.</p>
<p><b>EVP_DigestVerify()</b> is a one shot operation which verifies a single block of data in one function. For algorithms that support streaming it is equivalent to calling <b>EVP_DigestVerifyUpdate()</b> and <b>EVP_DigestVerifyFinal()</b>. For algorithms which do not support streaming (e.g. PureEdDSA) it is the only way to verify data.</p>
<p>In previous versions of OpenSSL there was a link between message digest types and public key algorithms. This meant that &quot;clone&quot; digests such as <b>EVP_dss1()</b> needed to be used to sign using SHA1 and DSA. This is no longer necessary and the use of clone digest is now discouraged.</p>
<p>For some key types and parameters the random number generator must be seeded. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p>
<p>The call to <b>EVP_DigestVerifyFinal()</b> internally finalizes a copy of the digest context. This means that <b>EVP_VerifyUpdate()</b> and <b>EVP_VerifyFinal()</b> can be called later to digest and verify additional data. Applications may disable this behavior by setting the EVP_MD_CTX_FLAG_FINALISE context flag via <b>EVP_MD_CTX_set_flags</b>(3).</p>
<p>Note that not all providers support continuation, in case the selected provider does not allow to duplicate contexts <b>EVP_DigestVerifyFinal()</b> will finalize the digest context and attempting to process additional data via <b>EVP_DigestVerifyUpdate()</b> will result in an error.</p>
<p><b>EVP_DigestVerifyInit()</b> and <b>EVP_DigestVerifyInit_ex()</b> functions can be called multiple times on a context and the parameters set by previous calls should be preserved if the <i>pkey</i> parameter is NULL. The call then just resets the state of the <i>ctx</i>.</p>
<p><b>EVP_DigestVerify()</b> can only be called once, and cannot be used again without reinitialising the <b>EVP_MD_CTX</b> by calling <b>EVP_DigestVerifyInit_ex()</b>.</p>
<p>Ignoring failure returns of <b>EVP_DigestVerifyInit()</b> and <b>EVP_DigestVerifyInit_ex()</b> functions can lead to subsequent undefined behavior when calling <b>EVP_DigestVerifyUpdate()</b>, <b>EVP_DigestVerifyFinal()</b>, or <b>EVP_DigestVerify()</b>.</p> <h2>SEE ALSO</h2>
<p><b>EVP_DigestSignInit</b>(3), <b>EVP_DigestInit</b>(3), <b>evp</b>(7), <b>HMAC</b>(3), <b>MD2</b>(3), <b>MD5</b>(3), <b>MDC2</b>(3), <b>RIPEMD160</b>(3), <b>SHA1</b>(3), <b>openssl-dgst</b>(1), <b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p><b>EVP_DigestVerifyInit()</b>, <b>EVP_DigestVerifyUpdate()</b> and <b>EVP_DigestVerifyFinal()</b> were added in OpenSSL 1.0.0.</p>
<p><b>EVP_DigestVerifyInit_ex()</b> was added in OpenSSL 3.0.</p>
<p><b>EVP_DigestVerifyUpdate()</b> was converted from a macro to a function in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
