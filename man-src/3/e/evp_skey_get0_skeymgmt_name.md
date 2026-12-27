---
title: "EVP_SKEY_get0_skeymgmt_name(3)"
name: "evp_skey_get0_skeymgmt_name"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_skey_get0_skeymgmt_name/"
description: "EVP_SKEY, EVP_SKEY_generate, EVP_SKEY_import, EVP_SKEY_import_raw_key, EVP_SKEY_import_SKEYMGMT, EVP_SKEY_up_ref, EVP_SKEY_export, EVP_SKEY_get0_raw_key, EVP_SKEY_get0_key_id, EVP_SKEY_get0_skeymgmt_name, EVP_SKEY_get0_provider_name, EVP_SKEY_free, EVP_SKEY_is_a, EVP_SKEY_to_provider – opaque symmetric key allocation and handling functions"
---

<p>EVP_SKEY, EVP_SKEY_generate, EVP_SKEY_import, EVP_SKEY_import_raw_key, EVP_SKEY_import_SKEYMGMT, EVP_SKEY_up_ref, EVP_SKEY_export, EVP_SKEY_get0_raw_key, EVP_SKEY_get0_key_id, EVP_SKEY_get0_skeymgmt_name, EVP_SKEY_get0_provider_name, EVP_SKEY_free, EVP_SKEY_is_a, EVP_SKEY_to_provider - opaque symmetric key allocation and handling functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 typedef evp_skey_st EVP_SKEY;
 EVP_SKEY *EVP_SKEY_generate(OSSL_LIB_CTX *libctx, const char *skeymgmtname,
                             const char *propquery, const OSSL_PARAM *params);
 EVP_SKEY *EVP_SKEY_import(OSSL_LIB_CTX *libctx, const char *skeymgmtname,
                           const char *propquery,
                           int selection, const OSSL_PARAM *params);
 EVP_SKEY *EVP_SKEY_import_raw_key(OSSL_LIB_CTX *libctx, const char *skeymgmtname,
                                   unsigned char *key, size_t len,
                                   const char *propquery);
 EVP_SKEY *EVP_SKEY_import_SKEYMGMT(OSSL_LIB_CTX *libctx, EVP_SKEYMGMT *skeymgmt,
                                    int selection, const OSSL_PARAM *params);
 int EVP_SKEY_export(const EVP_SKEY *skey, int selection,
                     OSSL_CALLBACK *export_cb, void *export_cbarg);
 int EVP_SKEY_get0_raw_key(const EVP_SKEY *skey, const unsigned char **key,
                          size_t *len);
 const char *EVP_SKEY_get0_key_id(const EVP_SKEY *skey);
 const char *EVP_SKEY_get0_skeymgmt_name(const EVP_SKEY *skey);
 const char *EVP_SKEY_get0_provider_name(const EVP_SKEY *skey);
 int EVP_SKEY_up_ref(EVP_SKEY *key);
 void EVP_SKEY_free(EVP_SKEY *key);
 int EVP_SKEY_is_a(const EVP_SKEY *skey, const char *name);
 EVP_SKEY *EVP_SKEY_to_provider(EVP_SKEY *skey, OSSL_LIB_CTX *libctx,
                                OSSL_PROVIDER *prov, const char *propquery);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_SKEY</b> is a generic structure to hold symmetric keys as opaque objects. The keys themselves are often referred to as the &quot;internal key&quot;, and are handled by providers using <b>EVP_SKEYMGMT</b>(3).</p>
<p>Conceptually, an <b>EVP_SKEY</b> internal key may hold a symmetric key, and along with those, key parameters if the key type requires them.</p>
<p>The <b>EVP_SKEY_generate()</b> functions creates a new <b>EVP_SKEY</b> object and initializes it according to the <b>params</b> argument.</p>
<p>The <b>EVP_SKEY_import()</b> function allocates an empty <b>EVP_SKEY</b> structure which is used by OpenSSL to store symmetric keys, assigns the <b>EVP_SKEYMGMT</b> object associated with the key, and initializes the object from the <b>params</b> argument.</p>
<p>The <b>EVP_SKEY_import_raw_key()</b> function is a helper that creates an <b>EVP_SKEY</b> object containing the raw byte representation of the symmetric keys from the buffer <i>key</i> having length <i>len</i>. The <i>skeymgmtname</i> defines the name of the target <b>EVP_SKEYMGMT</b> for the newly created key.</p>
<p>The <b>EVP_SKEY_import_SKEYMGMT()</b> function is a helper that creates an <b>EVP_SKEY</b> object containing the representation of the symmetric keys specific to the particular <b>EVP_SKEYMGMT</b>.</p>
<p>The <b>EVP_SKEY_export()</b> function extracts values from a key <i>skey</i> using the <i>selection</i>. <i>selection</i> is described below. It uses a callback <i>export_cb</i> that gets passed the value of <i>export_cbarg</i>. See <b>openssl-core.h</b>(7) for more information about the callback. Note that the <b>OSSL_PARAM</b>(3) array that is passed to the callback is not persistent after the callback returns.</p>
<p>The <b>EVP_SKEY_get0_raw_key()</b> returns a pointer to a raw key bytes to the passed address and sets the key len. The returned address is managed by the internal key management and shouldn't be freed explicitly. The operation can fail when the underlying key management doesn't support export of the secret key.</p>
<p>The <b>EVP_SKEY_get0_key_id()</b> returns a NUL-terminated string providing some human-readable identifier of the key if provided by the underlying key management. The pointer becomes invalid after freeing the EVP_SKEY object.</p>
<p>The <b>EVP_SKEY_get0_skeymgmt_name()</b> and <b>EVP_SKEY_get0_provider_name()</b> return the names of the associated EVP_SKEYMGMT object and its provider correspondingly.</p>
<p><b>EVP_SKEY_up_ref()</b> increments the reference count of <i>key</i>.</p>
<p><b>EVP_SKEY_free()</b> decrements the reference count of <i>key</i> and, if the reference count is zero, frees it. If <i>key</i> is NULL, nothing is done.</p>
<p><b>EVP_SKEY_is_a()</b> checks if the key type of <i>skey</i> is <i>name</i>.</p>
<p><b>EVP_SKEY_to_provider()</b> simplifies the task of importing a <i>skey</i> into a different provider identified by <i>prov</i>. If <i>prov</i> is NULL, the default provider for the key type identified via <i>skey</i> is used.</p> <h3>Selections</h3>
<p>The following constants can be used for <i>selection</i>:</p>
<dl> 
<dt><b>OSSL_SKEYMGMT_SELECT_SECRET_KEY</b></dt> 
<dd>Only the raw key representation will be selected.</dd> 
<dt><b>OSSL_SKEYMGMT_SELECT_PARAMETERS</b></dt> 
<dd>Only the key parameters will be selected. This includes optional key parameters.</dd> 
<dt><b>OSSL_SKEYMGMT_SELECT_ALL</b></dt> 
<dd>All parameters will be selected.</dd>
</dl> <h2>NOTES</h2>
<p>The <b>EVP_SKEY</b> structure is used by various OpenSSL functions which require a general symmetric key without reference to any particular algorithm.</p>
<p>The <b>EVP_SKEY_to_provider()</b> function will fail and return NULL if the origin key <i>skey</i> cannot be exported from its provider.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_SKEY_generate()</b>, <b>EVP_SKEY_import()</b>, <b>EVP_SKEY_import_raw_key()</b>, and <b>EVP_SKEY_import_SKEYMGMT()</b> return either the newly allocated <b>EVP_SKEY</b> structure or NULL if an error occurred.</p>
<p><b>EVP_SKEY_get0_key_id()</b> returns either a valid pointer or NULL.</p>
<p><b>EVP_SKEY_up_ref()</b> returns 1 for success and 0 on failure.</p>
<p><b>EVP_SKEY_export()</b> and <b>EVP_SKEY_get0_raw_key()</b> return 1 for success and 0 on failure.</p>
<p><b>EVP_SKEY_get0_skeymgmt_name()</b> and <b>EVP_SKEY_get0_provider_name()</b> return the names of the associated EVP_SKEYMGMT object and its provider correspondingly.</p>
<p><b>EVP_SKEY_is_a()</b> returns 1 if <i>skey</i> has the key type <i>name</i>, otherwise 0.</p>
<p><b>EVP_SKEY_to_provider()</b> returns a new <b>EVP_SKEY</b> suitable for operations with the <i>prov</i> provider or NULL in case of failure.</p> <h2>SEE ALSO</h2>
<p><b>EVP_SKEYMGMT</b>(3), <b>provider</b>(7), <b>OSSL_PARAM</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_SKEY</b> API and functions <b>EVP_SKEY_export()</b>, <b>EVP_SKEY_free()</b>, <b>EVP_SKEY_get0_raw_key()</b>, <b>EVP_SKEY_import()</b>, <b>EVP_SKEY_import_raw_key()</b>, <b>EVP_SKEY_up_ref()</b>, <b>EVP_SKEY_generate()</b>, <b>EVP_SKEY_get0_key_id()</b>, <b>EVP_SKEY_get0_provider_name()</b>, <b>EVP_SKEY_get0_skeymgmt_name()</b>, <b>EVP_SKEY_is_a()</b>, <b>EVP_SKEY_to_provider()</b> were introduced in OpenSSL 3.5.</p>
<p>The <b>EVP_SKEY_import_SKEYMGMT()</b> function was introduced in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
