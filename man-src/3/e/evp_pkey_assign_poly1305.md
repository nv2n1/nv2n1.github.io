---
title: "EVP_PKEY_assign_POLY1305(3)"
name: "evp_pkey_assign_poly1305"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_assign_poly1305/"
description: "EVP_PKEY_set1_RSA, EVP_PKEY_set1_DSA, EVP_PKEY_set1_DH, EVP_PKEY_set1_EC_KEY, EVP_PKEY_get1_RSA, EVP_PKEY_get1_DSA, EVP_PKEY_get1_DH, EVP_PKEY_get1_EC_KEY, EVP_PKEY_get0_RSA, EVP_PKEY_get0_DSA, EVP_PKEY_get0_DH, EVP_PKEY_get0_EC_KEY, EVP_PKEY_assign_RSA, EVP_PKEY_assign_DSA, EVP_PKEY_assign_DH, EVP_PKEY_assign_EC_KEY, EVP_PKEY_assign_POLY1305, EVP_PKEY_assign_SIPHASH, EVP_PKEY_get0_hmac, EVP_PKEY_get0_poly1305, EVP_PKEY_get0_siphash, EVP_PKEY_get0, EVP_PKEY_type, EVP_PKEY_get_id, EVP_PKEY_get_base_id, EVP_PKEY_id, EVP_PKEY_base_id – EVP_PKEY assignment functions"
---

<p>EVP_PKEY_set1_RSA, EVP_PKEY_set1_DSA, EVP_PKEY_set1_DH, EVP_PKEY_set1_EC_KEY, EVP_PKEY_get1_RSA, EVP_PKEY_get1_DSA, EVP_PKEY_get1_DH, EVP_PKEY_get1_EC_KEY, EVP_PKEY_get0_RSA, EVP_PKEY_get0_DSA, EVP_PKEY_get0_DH, EVP_PKEY_get0_EC_KEY, EVP_PKEY_assign_RSA, EVP_PKEY_assign_DSA, EVP_PKEY_assign_DH, EVP_PKEY_assign_EC_KEY, EVP_PKEY_assign_POLY1305, EVP_PKEY_assign_SIPHASH, EVP_PKEY_get0_hmac, EVP_PKEY_get0_poly1305, EVP_PKEY_get0_siphash, EVP_PKEY_get0, EVP_PKEY_type, EVP_PKEY_get_id, EVP_PKEY_get_base_id, EVP_PKEY_id, EVP_PKEY_base_id - EVP_PKEY assignment functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_get_id(const EVP_PKEY *pkey);
 int EVP_PKEY_get_base_id(const EVP_PKEY *pkey);
 int EVP_PKEY_type(int type);
 #define EVP_PKEY_id EVP_PKEY_get_id
 #define EVP_PKEY_base_id EVP_PKEY_get_base_id</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int EVP_PKEY_set1_RSA(EVP_PKEY *pkey, RSA *key);
 int EVP_PKEY_set1_DSA(EVP_PKEY *pkey, DSA *key);
 int EVP_PKEY_set1_DH(EVP_PKEY *pkey, DH *key);
 int EVP_PKEY_set1_EC_KEY(EVP_PKEY *pkey, EC_KEY *key);
 RSA *EVP_PKEY_get1_RSA(EVP_PKEY *pkey);
 DSA *EVP_PKEY_get1_DSA(EVP_PKEY *pkey);
 DH *EVP_PKEY_get1_DH(EVP_PKEY *pkey);
 EC_KEY *EVP_PKEY_get1_EC_KEY(EVP_PKEY *pkey);
 const unsigned char *EVP_PKEY_get0_hmac(const EVP_PKEY *pkey, size_t *len);
 const unsigned char *EVP_PKEY_get0_poly1305(const EVP_PKEY *pkey, size_t *len);
 const unsigned char *EVP_PKEY_get0_siphash(const EVP_PKEY *pkey, size_t *len);
 const RSA *EVP_PKEY_get0_RSA(const EVP_PKEY *pkey);
 const DSA *EVP_PKEY_get0_DSA(const EVP_PKEY *pkey);
 const DH *EVP_PKEY_get0_DH(const EVP_PKEY *pkey);
 const EC_KEY *EVP_PKEY_get0_EC_KEY(const EVP_PKEY *pkey);
 void *EVP_PKEY_get0(const EVP_PKEY *pkey);
 int EVP_PKEY_assign_RSA(EVP_PKEY *pkey, RSA *key);
 int EVP_PKEY_assign_DSA(EVP_PKEY *pkey, DSA *key);
 int EVP_PKEY_assign_DH(EVP_PKEY *pkey, DH *key);
 int EVP_PKEY_assign_EC_KEY(EVP_PKEY *pkey, EC_KEY *key);
 int EVP_PKEY_assign_POLY1305(EVP_PKEY *pkey, ASN1_OCTET_STRING *key);
 int EVP_PKEY_assign_SIPHASH(EVP_PKEY *pkey, ASN1_OCTET_STRING *key);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_get_base_id()</b> returns the type of <i>pkey</i>. For example an RSA key will return <b>EVP_PKEY_RSA</b>.</p>
<p><b>EVP_PKEY_get_id()</b> returns the actual NID associated with <i>pkey</i> only if the <i>pkey</i> type isn't implemented just in a <b>provider</b>(7). Historically keys using the same algorithm could use different NIDs. For example an RSA key could use the NIDs corresponding to the NIDs <b>NID_rsaEncryption</b> (equivalent to <b>EVP_PKEY_RSA</b>) or <b>NID_rsa</b> (equivalent to <b>EVP_PKEY_RSA2</b>). The use of alternative non-standard NIDs is now rare so <b>EVP_PKEY_RSA2</b> et al are not often seen in practice. <b>EVP_PKEY_get_id()</b> returns -1 (<b>EVP_PKEY_KEYMGMT</b>) if the <i>pkey</i> is only implemented in a <b>provider</b>(7).</p>
<p><b>EVP_PKEY_type()</b> returns the underlying type of the NID <i>type</i>. For example EVP_PKEY_type(EVP_PKEY_RSA2) will return <b>EVP_PKEY_RSA</b>.</p>
<p><b>EVP_PKEY_set1_RSA()</b>, <b>EVP_PKEY_set1_DSA()</b>, <b>EVP_PKEY_set1_DH()</b> and <b>EVP_PKEY_set1_EC_KEY()</b> set the key referenced by <i>pkey</i> to <i>key</i>. These functions are deprecated. Applications should instead use <b>EVP_PKEY_fromdata</b>(3).</p>
<p><b>EVP_PKEY_assign_RSA()</b>, <b>EVP_PKEY_assign_DSA()</b>, <b>EVP_PKEY_assign_DH()</b>, <b>EVP_PKEY_assign_EC_KEY()</b>, <b>EVP_PKEY_assign_POLY1305()</b> and <b>EVP_PKEY_assign_SIPHASH()</b> set the referenced key to <i>key</i> however these use the supplied <i>key</i> internally and so <i>key</i> will be freed when the parent <i>pkey</i> is freed. These macros are deprecated. Applications should instead read an EVP_PKEY directly using the OSSL_DECODER APIs (see <b>OSSL_DECODER_CTX_new_for_pkey</b>(3)), or construct an EVP_PKEY from data using <b>EVP_PKEY_fromdata</b>(3).</p>
<p><b>EVP_PKEY_get1_RSA()</b>, <b>EVP_PKEY_get1_DSA()</b>, <b>EVP_PKEY_get1_DH()</b> and <b>EVP_PKEY_get1_EC_KEY()</b> return the referenced key in <i>pkey</i> or NULL if the key is not of the correct type. The returned key must be freed after use. These functions are deprecated. Applications should instead use the EVP_PKEY directly where possible. If access to the low level key parameters is required then applications should use <b>EVP_PKEY_get_params</b>(3) and other similar functions. To write an EVP_PKEY out use the OSSL_ENCODER APIs (see <b>OSSL_ENCODER_CTX_new_for_pkey</b>(3)).</p>
<p><b>EVP_PKEY_get0_hmac()</b>, <b>EVP_PKEY_get0_poly1305()</b>, <b>EVP_PKEY_get0_siphash()</b>, <b>EVP_PKEY_get0_RSA()</b>, <b>EVP_PKEY_get0_DSA()</b>, <b>EVP_PKEY_get0_DH()</b> and <b>EVP_PKEY_get0_EC_KEY()</b> return the referenced key in <i>pkey</i> or NULL if the key is not of the correct type. The reference count of the returned key is <b>not</b> incremented and so the key must not be freed after use. These functions are deprecated. Applications should instead use the EVP_PKEY directly where possible. If access to the low level key parameters is required then applications should use <b>EVP_PKEY_get_params</b>(3) and other similar functions. To write an EVP_PKEY out use the OSSL_ENCODER APIs (see <b>OSSL_ENCODER_CTX_new_for_pkey</b>(3)). <b>EVP_PKEY_get0()</b> returns a pointer to the legacy key or NULL if the key is not legacy.</p>
<p>Note that if an EVP_PKEY was not constructed using one of the deprecated functions such as <b>EVP_PKEY_set1_RSA()</b>, <b>EVP_PKEY_set1_DSA()</b>, <b>EVP_PKEY_set1_DH()</b> or <b>EVP_PKEY_set1_EC_KEY()</b>, or via the similarly named <b>EVP_PKEY_assign</b> macros described above then the internal key will be managed by a provider (see <b>provider</b>(7)). In that case the key returned by <b>EVP_PKEY_get1_RSA()</b>, <b>EVP_PKEY_get1_DSA()</b>, <b>EVP_PKEY_get1_DH()</b>, <b>EVP_PKEY_get1_EC_KEY()</b>, <b>EVP_PKEY_get0_hmac()</b>, <b>EVP_PKEY_get0_poly1305()</b>, <b>EVP_PKEY_get0_siphash()</b>, <b>EVP_PKEY_get0_RSA()</b>, <b>EVP_PKEY_get0_DSA()</b>, <b>EVP_PKEY_get0_DH()</b> or <b>EVP_PKEY_get0_EC_KEY()</b> will be a cached copy of the provider's key. Subsequent updates to the provider's key will not be reflected back in the cached copy, and updates made by an application to the returned key will not be reflected back in the provider's key. Subsequent calls to <b>EVP_PKEY_get1_RSA()</b>, <b>EVP_PKEY_get1_DSA()</b>, <b>EVP_PKEY_get1_DH()</b> and <b>EVP_PKEY_get1_EC_KEY()</b> will always return the cached copy returned by the first call.</p> <h2>WARNINGS</h2>
<p>The following functions are only reliable with <b>EVP_PKEY</b>s that have been assigned an internal key with EVP_PKEY_assign_*():</p>
<p><b>EVP_PKEY_get_id()</b>, <b>EVP_PKEY_get_base_id()</b>, <b>EVP_PKEY_type()</b></p>
<p>For EVP_PKEY key type checking purposes, <b>EVP_PKEY_is_a</b>(3) is more generic.</p>
<p>For purposes of retrieving the name of the <b>EVP_PKEY</b> the function <b>EVP_PKEY_get0_type_name</b>(3) is more generally useful.</p>
<p>The keys returned from the functions <b>EVP_PKEY_get0_RSA()</b>, <b>EVP_PKEY_get0_DSA()</b>, <b>EVP_PKEY_get0_DH()</b> and <b>EVP_PKEY_get0_EC_KEY()</b> were changed to have a &quot;const&quot; return type in OpenSSL 3.0. As described above the keys returned may be cached copies of the key held in a provider. Due to this, and unlike in earlier versions of OpenSSL, they should be considered read-only copies of the key. Updates to these keys will not be reflected back in the provider side key. The <b>EVP_PKEY_get1_RSA()</b>, <b>EVP_PKEY_get1_DSA()</b>, <b>EVP_PKEY_get1_DH()</b> and <b>EVP_PKEY_get1_EC_KEY()</b> functions were not changed to have a &quot;const&quot; return type in order that applications can &quot;free&quot; the return value. However applications should still consider them as read-only copies.</p> <h2>NOTES</h2>
<p>In accordance with the OpenSSL naming convention the key obtained from or assigned to the <i>pkey</i> using the <b>1</b> functions must be freed as well as <i>pkey</i>.</p>
<p><b>EVP_PKEY_assign_RSA()</b>, <b>EVP_PKEY_assign_DSA()</b>, <b>EVP_PKEY_assign_DH()</b>, <b>EVP_PKEY_assign_EC_KEY()</b>, <b>EVP_PKEY_assign_POLY1305()</b> and <b>EVP_PKEY_assign_SIPHASH()</b> are implemented as macros.</p>
<p><b>EVP_PKEY_assign_EC_KEY()</b> looks at the curve name id to determine if the passed <b>EC_KEY</b> is an <b>SM2</b>(7) key, and will set the <b>EVP_PKEY</b> type to <b>EVP_PKEY_SM2</b> in that case, instead of <b>EVP_PKEY_EC</b>.</p>
<p>Most applications wishing to know a key type will simply call <b>EVP_PKEY_get_base_id()</b> and will not care about the actual type: which will be identical in almost all cases.</p>
<p>Previous versions of this document suggested using EVP_PKEY_type(pkey-&gt;type) to determine the type of a key. Since <b>EVP_PKEY</b> is now opaque this is no longer possible: the equivalent is EVP_PKEY_get_base_id(pkey).</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_set1_RSA()</b>, <b>EVP_PKEY_set1_DSA()</b>, <b>EVP_PKEY_set1_DH()</b> and <b>EVP_PKEY_set1_EC_KEY()</b> return 1 for success or 0 for failure.</p>
<p><b>EVP_PKEY_get1_RSA()</b>, <b>EVP_PKEY_get1_DSA()</b>, <b>EVP_PKEY_get1_DH()</b> and <b>EVP_PKEY_get1_EC_KEY()</b> return the referenced key or NULL if an error occurred.</p>
<p><b>EVP_PKEY_assign_RSA()</b>, <b>EVP_PKEY_assign_DSA()</b>, <b>EVP_PKEY_assign_DH()</b>, <b>EVP_PKEY_assign_EC_KEY()</b>, <b>EVP_PKEY_assign_POLY1305()</b> and <b>EVP_PKEY_assign_SIPHASH()</b> return 1 for success and 0 for failure.</p>
<p><b>EVP_PKEY_get_base_id()</b>, <b>EVP_PKEY_get_id()</b> and <b>EVP_PKEY_type()</b> return a key type or <b>NID_undef</b> (equivalently <b>EVP_PKEY_NONE</b>) on error.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_new</b>(3), <b>SM2</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_id()</b> and <b>EVP_PKEY_base_id()</b> functions were renamed to include &quot;get&quot; in their names in OpenSSL 3.0, respectively. The old names are kept as non-deprecated alias macros.</p>
<p>EVP_PKEY_set1_RSA, EVP_PKEY_set1_DSA, EVP_PKEY_set1_DH, EVP_PKEY_set1_EC_KEY, EVP_PKEY_get1_RSA, EVP_PKEY_get1_DSA, EVP_PKEY_get1_DH, EVP_PKEY_get1_EC_KEY, EVP_PKEY_get0_RSA, EVP_PKEY_get0_DSA, EVP_PKEY_get0_DH, EVP_PKEY_get0_EC_KEY, EVP_PKEY_assign_RSA, EVP_PKEY_assign_DSA, EVP_PKEY_assign_DH, EVP_PKEY_assign_EC_KEY, EVP_PKEY_assign_POLY1305, EVP_PKEY_assign_SIPHASH, EVP_PKEY_get0_hmac, EVP_PKEY_get0_poly1305 and EVP_PKEY_get0_siphash were deprecated in OpenSSL 3.0.</p>
<p>The return value from EVP_PKEY_get0_RSA, EVP_PKEY_get0_DSA, EVP_PKEY_get0_DH, EVP_PKEY_get0_EC_KEY were made const in OpenSSL 3.0.</p>
<p>The function <b>EVP_PKEY_set_alias_type()</b> was previously documented on this page. It was removed in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
