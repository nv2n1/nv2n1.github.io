---
title: "EVP_DigestSignInit_ex(3)"
name: "evp_digestsigninit_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_digestsigninit_ex/"
description: "EVP_DigestSignInit_ex, EVP_DigestSignInit, EVP_DigestSignUpdate, EVP_DigestSignFinal, EVP_DigestSign – EVP signing functions"
---

<p>EVP_DigestSignInit_ex, EVP_DigestSignInit, EVP_DigestSignUpdate, EVP_DigestSignFinal, EVP_DigestSign – EVP signing functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_DigestSignInit_ex(EVP_MD_CTX *ctx, EVP_PKEY_CTX **pctx,
                           const char *mdname, OSSL_LIB_CTX *libctx,
                           const char *props, EVP_PKEY *pkey,
                           const OSSL_PARAM params[]);
 int EVP_DigestSignInit(EVP_MD_CTX *ctx, EVP_PKEY_CTX **pctx,
                        const EVP_MD *type, ENGINE *e, EVP_PKEY *pkey);
 int EVP_DigestSignUpdate(EVP_MD_CTX *ctx, const void *d, size_t cnt);
 int EVP_DigestSignFinal(EVP_MD_CTX *ctx, unsigned char *sig, size_t *siglen);
 int EVP_DigestSign(EVP_MD_CTX *ctx, unsigned char *sig,
                    size_t *siglen, const unsigned char *tbs,
                    size_t tbslen);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP signature routines are a high-level interface to digital signatures. Input data is digested first before the signing takes place.</p>
<p><b>EVP_DigestSignInit_ex()</b> sets up signing context <i>ctx</i> to use a digest with the name <i>mdname</i> and private key <i>pkey</i>. The name of the digest to be used is passed to the provider of the signature algorithm in use. How that provider interprets the digest name is provider specific. The provider may implement that digest directly itself or it may (optionally) choose to fetch it (which could result in a digest from a different provider being selected). If the provider supports fetching the digest then it may use the <i>props</i> argument for the properties to be used during the fetch. Finally, the passed parameters <i>params</i>, if not NULL, are set on the context before returning.</p>
<p>The <i>pkey</i> algorithm is used to fetch a <b>EVP_SIGNATURE</b> method implicitly, to be used for the actual signing. See &quot;Implicit fetch&quot; in <b>provider</b>(7) for more information about implicit fetches.</p>
<p>The OpenSSL default and legacy providers support fetching digests and can fetch those digests from any available provider. The OpenSSL FIPS provider also supports fetching digests but will only fetch digests that are themselves implemented inside the FIPS provider.</p>
<p><i>ctx</i> must be created with <b>EVP_MD_CTX_new()</b> before calling this function. If <i>pctx</i> is not NULL, the EVP_PKEY_CTX of the signing operation will be written to <i>*pctx</i>: this can be used to set alternative signing options. Note that any existing value in <i>*pctx</i> is overwritten. The EVP_PKEY_CTX value returned must not be freed directly by the application if <i>ctx</i> is not assigned an EVP_PKEY_CTX value before being passed to <b>EVP_DigestSignInit_ex()</b> (which means the EVP_PKEY_CTX is created inside <b>EVP_DigestSignInit_ex()</b> and it will be freed automatically when the EVP_MD_CTX is freed). If the EVP_PKEY_CTX to be used is created by EVP_DigestSignInit_ex then it will use the <b>OSSL_LIB_CTX</b> specified in <i>libctx</i> and the property query string specified in <i>props</i>.</p>
<p>The digest <i>mdname</i> may be NULL if the signing algorithm supports it. The <i>props</i> argument can always be NULL.</p>
<p>No <b>EVP_PKEY_CTX</b> will be created by <b>EVP_DigestSignInit_ex()</b> if the passed <i>ctx</i> has already been assigned one via <b>EVP_MD_CTX_set_pkey_ctx</b>(3). See also <b>SM2</b>(7).</p>
<p>Only EVP_PKEY types that support signing can be used with these functions. This includes MAC algorithms where the MAC generation is considered as a form of &quot;signing&quot;. Built-in EVP_PKEY types supported by these functions are CMAC, Poly1305, DSA, ECDSA, HMAC, RSA, SipHash, Ed25519 and Ed448.</p>
<p>Not all digests can be used for all key types. The following combinations apply.</p>
<dl> 
<dt>DSA</dt> 
<dd>Supports SHA1, SHA224, SHA256, SHA384 and SHA512</dd> 
<dt>ECDSA</dt> 
<dd>Supports SHA1, SHA224, SHA256, SHA384, SHA512 and SM3</dd> 
<dt>RSA with no padding</dt> 
<dd>Supports no digests (the digest <i>type</i> must be NULL)</dd> 
<dt>RSA with X931 padding</dt> 
<dd>Supports SHA1, SHA256, SHA384 and SHA512</dd> 
<dt>All other RSA padding types</dt> 
<dd>Support SHA1, SHA224, SHA256, SHA384, SHA512, MD5, MD5_SHA1, MD2, MD4, MDC2, SHA3-224, SHA3-256, SHA3-384, SHA3-512</dd> 
<dt>Ed25519 and Ed448</dt> 
<dd>Support no digests (the digest <i>type</i> must be NULL)</dd> 
<dt>HMAC</dt> 
<dd>Supports any digest</dd> 
<dt>CMAC, Poly1305 and SipHash</dt> 
<dd>Will ignore any digest provided.</dd>
</dl>
<p>If RSA-PSS is used and restrictions apply then the digest must match.</p>
<p><b>EVP_DigestSignInit()</b> works in the same way as <b>EVP_DigestSignInit_ex()</b> except that the <i>mdname</i> parameter will be inferred from the supplied digest <i>type</i>, and <i>props</i> will be NULL. <i>e</i> <b>must</b> be NULL.</p>
<p><b>EVP_DigestSignUpdate()</b> hashes <i>cnt</i> bytes of data at <i>d</i> into the signature context <i>ctx</i>. This function can be called several times on the same <i>ctx</i> to include additional data. <i>ctx</i> <b>MUST NOT</b> be NULL.</p>
<p>Unless <i>sig</i> is NULL <b>EVP_DigestSignFinal()</b> signs the data in <i>ctx</i> and places the signature in <i>sig</i>. Otherwise the maximum necessary size of the output buffer is written to the <i>siglen</i> parameter. If <i>sig</i> is not NULL then before the call the <i>siglen</i> parameter should contain the length of the <i>sig</i> buffer. If the call is successful the signature is written to <i>sig</i> and the amount of data written to <i>siglen</i>.</p>
<p><b>EVP_DigestSign()</b> is similar to a single call to <b>EVP_DigestSignUpdate()</b> and <b>EVP_DigestSignFinal()</b>. Unless <i>sig</i> is NULL, <b>EVP_DigestSign()</b> signs the data <i>tbs</i> of length <i>tbslen</i> bytes and places the signature in a buffer <i>sig</i> of size <i>siglen</i>. If <i>sig</i> is NULL, the maximum necessary size of the signature buffer is written to the <i>siglen</i> parameter.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_DigestSignInit()</b>, <b>EVP_DigestSignUpdate()</b>, <b>EVP_DigestSignFinal()</b> and <b>EVP_DigestSign()</b> return 1 for success and 0 for failure.</p>
<p>The error codes can be obtained from <b>ERR_get_error</b>(3).</p> <h2>NOTES</h2>
<p>The <b>EVP</b> interface to digital signatures should almost always be used in preference to the low-level interfaces. This is because the code then becomes transparent to the algorithm used and much more flexible.</p>
<p><b>EVP_DigestSign()</b> is a one shot operation which signs a single block of data in one function. For algorithms that support streaming it is equivalent to calling <b>EVP_DigestSignUpdate()</b> and <b>EVP_DigestSignFinal()</b>. For algorithms which do not support streaming (e.g. PureEdDSA) it is the only way to sign data.</p>
<p>In previous versions of OpenSSL there was a link between message digest types and public key algorithms. This meant that &quot;clone&quot; digests such as <b>EVP_dss1()</b> needed to be used to sign using SHA1 and DSA. This is no longer necessary and the use of clone digest is now discouraged.</p>
<p>For some key types and parameters the random number generator must be seeded. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p>
<p>The call to <b>EVP_DigestSignFinal()</b> internally finalizes a copy of the digest context. This means that calls to <b>EVP_DigestSignUpdate()</b> and <b>EVP_DigestSignFinal()</b> can be called later to digest and sign additional data. Applications may disable this behavior by setting the EVP_MD_CTX_FLAG_FINALISE context flag via <b>EVP_MD_CTX_set_flags</b>(3).</p>
<p>Note that not all providers support continuation, in case the selected provider does not allow to duplicate contexts <b>EVP_DigestSignFinal()</b> will finalize the digest context and attempting to process additional data via <b>EVP_DigestSignUpdate()</b> will result in an error.</p>
<p><b>EVP_DigestSignInit()</b> and <b>EVP_DigestSignInit_ex()</b> functions can be called multiple times on a context and the parameters set by previous calls should be preserved if the <i>pkey</i> parameter is NULL. The call then just resets the state of the <i>ctx</i>.</p>
<p><b>EVP_DigestSign()</b> can not be called again, once a signature is generated (by passing <i>sig</i> as non NULL), unless the <b>EVP_MD_CTX</b> is reinitialised by calling <b>EVP_DigestSignInit_ex()</b>.</p>
<p>Ignoring failure returns of <b>EVP_DigestSignInit()</b> and <b>EVP_DigestSignInit_ex()</b> functions can lead to subsequent undefined behavior when calling <b>EVP_DigestSignUpdate()</b>, <b>EVP_DigestSignFinal()</b>, or <b>EVP_DigestSign()</b>.</p>
<p>The use of <b>EVP_PKEY_get_size()</b> with these functions is discouraged because some signature operations may have a signature length which depends on the parameters set. As a result <b>EVP_PKEY_get_size()</b> would have to return a value which indicates the maximum possible signature for any set of parameters.</p> <h2>SEE ALSO</h2>
<p><b>EVP_DigestVerifyInit</b>(3), <b>EVP_DigestInit</b>(3), <b>evp</b>(7), <b>HMAC</b>(3), <b>MD2</b>(3), <b>MD5</b>(3), <b>MDC2</b>(3), <b>RIPEMD160</b>(3), <b>SHA1</b>(3), <b>openssl-dgst</b>(1), <b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p><b>EVP_DigestSignInit()</b>, <b>EVP_DigestSignUpdate()</b> and <b>EVP_DigestSignFinal()</b> were added in OpenSSL 1.0.0.</p>
<p><b>EVP_DigestSignInit_ex()</b> was added in OpenSSL 3.0.</p>
<p><b>EVP_DigestSignUpdate()</b> was converted from a macro to a function in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
