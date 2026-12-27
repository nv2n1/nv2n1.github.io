---
title: "EVP_PKEY_new_raw_private_key_ex(3)"
name: "evp_pkey_new_raw_private_key_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_new_raw_private_key_ex/"
description: "EVP_PKEY, EVP_PKEY_new, EVP_PKEY_up_ref, EVP_PKEY_dup, EVP_PKEY_free, EVP_PKEY_new_raw_private_key_ex, EVP_PKEY_new_raw_private_key, EVP_PKEY_new_raw_public_key_ex, EVP_PKEY_new_raw_public_key, EVP_PKEY_new_CMAC_key, EVP_PKEY_new_mac_key, EVP_PKEY_get_raw_private_key, EVP_PKEY_get_raw_public_key – public/private key allocation and raw key handling functions"
---

<p>EVP_PKEY, EVP_PKEY_new, EVP_PKEY_up_ref, EVP_PKEY_dup, EVP_PKEY_free, EVP_PKEY_new_raw_private_key_ex, EVP_PKEY_new_raw_private_key, EVP_PKEY_new_raw_public_key_ex, EVP_PKEY_new_raw_public_key, EVP_PKEY_new_CMAC_key, EVP_PKEY_new_mac_key, EVP_PKEY_get_raw_private_key, EVP_PKEY_get_raw_public_key - public/private key allocation and raw key handling functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 typedef evp_pkey_st EVP_PKEY;
 EVP_PKEY *EVP_PKEY_new(void);
 int EVP_PKEY_up_ref(EVP_PKEY *key);
 EVP_PKEY *EVP_PKEY_dup(EVP_PKEY *key);
 void EVP_PKEY_free(EVP_PKEY *key);
 EVP_PKEY *EVP_PKEY_new_raw_private_key_ex(OSSL_LIB_CTX *libctx,
                                           const char *keytype,
                                           const char *propq,
                                           const unsigned char *key,
                                           size_t keylen);
 EVP_PKEY *EVP_PKEY_new_raw_private_key(int type, ENGINE *e,
                                        const unsigned char *key, size_t keylen);
 EVP_PKEY *EVP_PKEY_new_raw_public_key_ex(OSSL_LIB_CTX *libctx,
                                          const char *keytype,
                                          const char *propq,
                                          const unsigned char *key,
                                          size_t keylen);
 EVP_PKEY *EVP_PKEY_new_raw_public_key(int type, ENGINE *e,
                                       const unsigned char *key, size_t keylen);
 EVP_PKEY *EVP_PKEY_new_mac_key(int type, ENGINE *e, const unsigned char *key,
                                int keylen);
 int EVP_PKEY_get_raw_private_key(const EVP_PKEY *pkey, unsigned char *priv,
                                  size_t *len);
 int EVP_PKEY_get_raw_public_key(const EVP_PKEY *pkey, unsigned char *pub,
                                 size_t *len);</code></pre><p>The following function has been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> EVP_PKEY *EVP_PKEY_new_CMAC_key(ENGINE *e, const unsigned char *priv,
                                 size_t len, const EVP_CIPHER *cipher);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY</b> is a generic structure to hold diverse types of asymmetric keys (also known as &quot;key pairs&quot;), and can be used for diverse operations, like signing, verifying signatures, key derivation, etc. The asymmetric keys themselves are often referred to as the &quot;internal key&quot;, and are handled by providers through <b>EVP_KEYMGMT</b>(3).</p>
<p>Conceptually, an <b>EVP_PKEY</b> internal key may hold a private key, a public key, or both (a keypair), and along with those, key parameters if the key type requires them. The presence of these components determine what operations can be made; for example, signing normally requires the presence of a private key, and verifying normally requires the presence of a public key.</p>
<p><b>EVP_PKEY</b> has also been used for MAC algorithm that were conceived as producing signatures, although not being public key algorithms; &quot;POLY1305&quot;, &quot;SIPHASH&quot;, &quot;HMAC&quot;, &quot;CMAC&quot;. This usage is considered legacy and is discouraged in favor of the <b>EVP_MAC</b>(3) API.</p>
<p>The <b>EVP_PKEY_new()</b> function allocates an empty <b>EVP_PKEY</b> structure which is used by OpenSSL to store public and private keys. The reference count is set to <b>1</b>.</p>
<p><b>EVP_PKEY_up_ref()</b> increments the reference count of <i>key</i>.</p>
<p><b>EVP_PKEY_dup()</b> duplicates the <i>key</i>. The <i>key</i> must not be a raw key, otherwise the duplication will fail.</p>
<p><b>EVP_PKEY_free()</b> decrements the reference count of <i>key</i> and, if the reference count is zero, frees it up. If <i>key</i> is NULL, nothing is done.</p>
<p><b>EVP_PKEY_new_raw_private_key_ex()</b> allocates a new <b>EVP_PKEY</b>. A provider for the key is found using the library context <i>libctx</i> and the property query string <i>propq</i>. The <i>keytype</i> argument indicates what kind of key this is. The value should be a string for a public key algorithm that supports raw private keys, e.g., one of: &quot;ED25519&quot;, &quot;ED448&quot;, &quot;X25519&quot;, &quot;X448&quot;, &quot;ML-DSA-44&quot;, &quot;ML-DSA-65&quot;, &quot;ML-DSA-87&quot;, &quot;ML-KEM-512&quot;, &quot;ML-KEM-768&quot;, or &quot;ML-KEM-1024&quot;. <i>key</i> points to the raw private key data for this <b>EVP_PKEY</b> which should be of length <i>keylen</i>. The length should be appropriate for the type of the key. The public key data will be automatically derived from the given private key data (if appropriate for the algorithm type).</p>
<p><b>EVP_PKEY_new_raw_private_key()</b> does the same as <b>EVP_PKEY_new_raw_private_key_ex()</b> except that the default library context and default property query are used instead. <i>e</i> <b>must</b> be NULL. The <i>type</i> argument indicates what kind of key this is. The value should be a NID for a public key algorithm that supports raw private keys, i.e. one of <b>EVP_PKEY_X25519</b>, <b>EVP_PKEY_ED25519</b>, <b>EVP_PKEY_X448</b> or <b>EVP_PKEY_ED448</b>.</p>
<p><b>EVP_PKEY_new_raw_private_key_ex()</b> and <b>EVP_PKEY_new_raw_private_key()</b> may also be used with most MACs implemented as public key algorithms, so key types such as &quot;HMAC&quot;, &quot;POLY1305&quot;, &quot;SIPHASH&quot;, or their NID form <b>EVP_PKEY_POLY1305</b>, <b>EVP_PKEY_SIPHASH</b>, <b>EVP_PKEY_HMAC</b> are also accepted. This usage is, as mentioned above, discouraged in favor of the <b>EVP_MAC</b>(3) API.</p>
<p><b>EVP_PKEY_new_raw_public_key_ex()</b> works in the same way as <b>EVP_PKEY_new_raw_private_key_ex()</b> except that <i>key</i> points to the raw public key data. The <b>EVP_PKEY</b> structure will be initialised without any private key information. Algorithm types that support raw public keys are <b>ED25519</b>, <b>ED448</b>, <b>X25519</b>, <b>X448</b>, &quot;ML-DSA-44&quot;, &quot;ML-DSA-65&quot;, &quot;ML-DSA-87&quot;, <b>ML-KEM-512</b>, <b>ML-KEM-768</b>, and <b>ML-KEM-1024</b>.</p>
<p><b>EVP_PKEY_new_raw_public_key()</b> works in the same way as <b>EVP_PKEY_new_raw_private_key_ex()</b> except that <i>key</i> points to the raw public key data. The <b>EVP_PKEY</b> structure will be initialised without any private key information.</p>
<p><b>EVP_PKEY_new_mac_key()</b> works in the same way as <b>EVP_PKEY_new_raw_private_key()</b>. New applications should use <b>EVP_PKEY_new_raw_private_key()</b> instead.</p>
<p><b>EVP_PKEY_get_raw_private_key()</b> fills the buffer provided by <i>priv</i> with raw private key data. The size of the <i>priv</i> buffer should be in <i>*len</i> on entry to the function, and on exit <i>*len</i> is updated with the number of bytes actually written. If the buffer <i>priv</i> is NULL then <i>*len</i> is populated with the number of bytes required to hold the key. The calling application is responsible for ensuring that the buffer is large enough to receive the private key data. This function only works for algorithms that support raw private keys. These include: <b>ED25519</b>, <b>ED448</b>, <b>X25519</b>, <b>X448</b>, <b>HMAC</b>, <b>POLY1305</b>, and <b>SIPHASH</b>. <b>EVP_PKEY_get_raw_private_key()</b> also works with &quot;ML-DSA-44&quot;, &quot;ML-DSA-65&quot;, &quot;ML-DSA-87&quot;, <b>ML-KEM-512</b>, <b>ML-KEM-768</b> and <b>ML-KEM-1024</b> keys, which don't have legacy numeric <i>NID</i> assignments, but their raw form is nevertheless available.</p>
<p><b>EVP_PKEY_get_raw_public_key()</b> fills the buffer provided by <i>pub</i> with raw public key data. The size of the <i>pub</i> buffer should be in <i>*len</i> on entry to the function, and on exit <i>*len</i> is updated with the number of bytes actually written. If the buffer <i>pub</i> is NULL then <i>*len</i> is populated with the number of bytes required to hold the key. The calling application is responsible for ensuring that the buffer is large enough to receive the public key data. This function only works for algorithms that support raw public keys. These include: <b>ED25519</b>, <b>ED448</b>, <b>X25519</b>, and <b>X448</b> <b>EVP_PKEY_get_raw_public_key()</b> also works with &quot;ML-DSA-44&quot;, &quot;ML-DSA-65&quot;, &quot;ML-DSA-87&quot;, <b>ML-KEM-512</b>, <b>ML-KEM-768</b> and <b>ML-KEM-1024</b> keys, which don't have legacy numeric <i>NID</i> assignments, but their raw form is nevertheless available.</p>
<p><b>EVP_PKEY_new_CMAC_key()</b> works in the same way as <b>EVP_PKEY_new_raw_private_key()</b> except it is only for the <b>EVP_PKEY_CMAC</b> algorithm type. In addition to the raw private key data, it also takes a cipher algorithm to be used during creation of a CMAC in the <b>cipher</b> argument. The cipher should be a standard encryption-only cipher. For example AEAD and XTS ciphers should not be used.</p>
<p>Applications should use the <b>EVP_MAC</b>(3) API instead and set the <b>OSSL_MAC_PARAM_CIPHER</b> parameter on the <b>EVP_MAC_CTX</b> object with the name of the cipher being used.</p> <h2>NOTES</h2>
<p>The <b>EVP_PKEY</b> structure is used by various OpenSSL functions which require a general private key without reference to any particular algorithm.</p>
<p>The structure returned by <b>EVP_PKEY_new()</b> is empty. To add a private or public key to this empty structure use the appropriate functions described in <b>EVP_PKEY_set1_RSA</b>(3), <b>EVP_PKEY_set1_DSA</b>(3), <b>EVP_PKEY_set1_DH</b>(3) or <b>EVP_PKEY_set1_EC_KEY</b>(3) for legacy key types implemented in internal OpenSSL providers.</p>
<p>For fully provider-managed key types (see <b>provider-keymgmt</b>(7)), possibly implemented in external providers, use functions such as <b>EVP_PKEY_set1_encoded_public_key</b>(3) or <b>EVP_PKEY_fromdata</b>(3) to populate key data.</p>
<p>Generally caution is advised for using an <b>EVP_PKEY</b> structure across different library contexts: In order for an <b>EVP_PKEY</b> to be shared by multiple library contexts the providers associated with the library contexts must have key managers that support the key type and implement the <b>OSSL_FUNC_keymgmt_import()</b> and <b>OSSL_FUNC_keymgmt_export()</b> functions.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_new()</b>, <b>EVP_PKEY_new_raw_private_key()</b>, <b>EVP_PKEY_new_raw_public_key()</b>, <b>EVP_PKEY_new_CMAC_key()</b> and <b>EVP_PKEY_new_mac_key()</b> return either the newly allocated <b>EVP_PKEY</b> structure or NULL if an error occurred.</p>
<p><b>EVP_PKEY_dup()</b> returns the key duplicate or NULL if an error occurred.</p>
<p><b>EVP_PKEY_up_ref()</b>, <b>EVP_PKEY_get_raw_private_key()</b> and <b>EVP_PKEY_get_raw_public_key()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_set1_RSA</b>(3), <b>EVP_PKEY_set1_DSA</b>(3), <b>EVP_PKEY_set1_DH</b>(3), <b>EVP_PKEY_set1_EC_KEY</b>(3), <b>EVP_PKEY-ED25519</b>(7), <b>EVP_PKEY-ED448</b>(7). <b>EVP_PKEY-HMAC</b>(7), <b>EVP_PKEY-Poly1305</b>(7), <b>EVP_PKEY-Siphash</b>(7), <b>EVP_PKEY-X25519</b>(7), <b>EVP_PKEY-X448</b>(7), <b>EVP_PKEY-ML-DSA</b>(7), <b>EVP_PKEY-ML-KEM</b>(7).</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_new()</b> and <b>EVP_PKEY_free()</b> functions exist in all versions of OpenSSL.</p>
<p>The <b>EVP_PKEY_up_ref()</b> function was added in OpenSSL 1.1.0.</p>
<p>The <b>EVP_PKEY_new_raw_private_key()</b>, <b>EVP_PKEY_new_raw_public_key()</b>, <b>EVP_PKEY_new_CMAC_key()</b>, <b>EVP_PKEY_new_raw_private_key()</b> and <b>EVP_PKEY_get_raw_public_key()</b> functions were added in OpenSSL 1.1.1.</p>
<p>The <b>EVP_PKEY_dup()</b>, <b>EVP_PKEY_new_raw_private_key_ex()</b>, and <b>EVP_PKEY_new_raw_public_key_ex()</b> functions were added in OpenSSL 3.0.</p>
<p>The <b>EVP_PKEY_new_CMAC_key()</b> was deprecated in OpenSSL 3.0.</p>
<p>The documentation of <b>EVP_PKEY</b> was amended in OpenSSL 3.0 to allow there to be the private part of the keypair without the public part, where this was previously implied to be disallowed.</p>
<p>Support for <b>ML-DSA</b> and <b>ML-KEM</b> was added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
