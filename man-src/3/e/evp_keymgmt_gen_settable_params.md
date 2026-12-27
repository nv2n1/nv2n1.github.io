---
title: "EVP_KEYMGMT_gen_settable_params(3)"
name: "evp_keymgmt_gen_settable_params"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_keymgmt_gen_settable_params/"
description: "EVP_KEYMGMT, EVP_KEYMGMT_fetch, EVP_KEYMGMT_up_ref, EVP_KEYMGMT_free, EVP_KEYMGMT_get0_provider, EVP_KEYMGMT_is_a, EVP_KEYMGMT_get0_description, EVP_KEYMGMT_get0_name, EVP_KEYMGMT_do_all_provided, EVP_KEYMGMT_names_do_all, EVP_KEYMGMT_gettable_params, EVP_KEYMGMT_settable_params, EVP_KEYMGMT_gen_gettable_params, EVP_KEYMGMT_gen_settable_params – EVP key management routines"
---

<p>EVP_KEYMGMT, EVP_KEYMGMT_fetch, EVP_KEYMGMT_up_ref, EVP_KEYMGMT_free, EVP_KEYMGMT_get0_provider, EVP_KEYMGMT_is_a, EVP_KEYMGMT_get0_description, EVP_KEYMGMT_get0_name, EVP_KEYMGMT_do_all_provided, EVP_KEYMGMT_names_do_all, EVP_KEYMGMT_gettable_params, EVP_KEYMGMT_settable_params, EVP_KEYMGMT_gen_gettable_params, EVP_KEYMGMT_gen_settable_params - EVP key management routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 typedef struct evp_keymgmt_st EVP_KEYMGMT;
 EVP_KEYMGMT *EVP_KEYMGMT_fetch(OSSL_LIB_CTX *ctx, const char *algorithm,
                                const char *properties);
 int EVP_KEYMGMT_up_ref(EVP_KEYMGMT *keymgmt);
 void EVP_KEYMGMT_free(EVP_KEYMGMT *keymgmt);
 const OSSL_PROVIDER *EVP_KEYMGMT_get0_provider(const EVP_KEYMGMT *keymgmt);
 int EVP_KEYMGMT_is_a(const EVP_KEYMGMT *keymgmt, const char *name);
 const char *EVP_KEYMGMT_get0_name(const EVP_KEYMGMT *keymgmt);
 const char *EVP_KEYMGMT_get0_description(const EVP_KEYMGMT *keymgmt);
 void EVP_KEYMGMT_do_all_provided(OSSL_LIB_CTX *libctx,
                                  void (*fn)(EVP_KEYMGMT *keymgmt, void *arg),
                                  void *arg);
 int EVP_KEYMGMT_names_do_all(const EVP_KEYMGMT *keymgmt,
                              void (*fn)(const char *name, void *data),
                              void *data);
 const OSSL_PARAM *EVP_KEYMGMT_gettable_params(const EVP_KEYMGMT *keymgmt);
 const OSSL_PARAM *EVP_KEYMGMT_settable_params(const EVP_KEYMGMT *keymgmt);
 const OSSL_PARAM *EVP_KEYMGMT_gen_settable_params(const EVP_KEYMGMT *keymgmt);
 const OSSL_PARAM *EVP_KEYMGMT_gen_gettable_params(const EVP_KEYMGMT *keymgmt);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_KEYMGMT</b> is a method object that represents key management implementations for different cryptographic algorithms. This method object provides functionality to have providers import key material from the outside, as well as export key material to the outside. Most of the functionality can only be used internally and has no public interface, this object is simply passed into other functions when needed.</p>
<p><b>EVP_KEYMGMT_fetch()</b> looks for an algorithm within the provider that has been loaded into the <b>OSSL_LIB_CTX</b> given by <i>ctx</i>, having the name given by <i>algorithm</i> and the properties given by <i>properties</i>.</p>
<p><b>EVP_KEYMGMT_up_ref()</b> increments the reference count for the given <b>EVP_KEYMGMT</b> <i>keymgmt</i>.</p>
<p><b>EVP_KEYMGMT_free()</b> decrements the reference count for the given <b>EVP_KEYMGMT</b> <i>keymgmt</i>, and when the count reaches zero, frees it. If the argument is NULL, nothing is done.</p>
<p><b>EVP_KEYMGMT_get0_provider()</b> returns the provider that has this particular implementation.</p>
<p><b>EVP_KEYMGMT_is_a()</b> checks if <i>keymgmt</i> is an implementation of an algorithm that's identifiable with <i>name</i>.</p>
<p><b>EVP_KEYMGMT_get0_name()</b> returns the algorithm name from the provided implementation for the given <i>keymgmt</i>. Note that the <i>keymgmt</i> may have multiple synonyms associated with it. In this case the first name from the algorithm definition is returned. Ownership of the returned string is retained by the <i>keymgmt</i> object and should not be freed by the caller.</p>
<p><b>EVP_KEYMGMT_names_do_all()</b> traverses all names for the <i>keymgmt</i>, and calls <i>fn</i> with each name and <i>data</i>.</p>
<p><b>EVP_KEYMGMT_get0_description()</b> returns a description of the <i>keymgmt</i>, meant for display and human consumption. The description is at the discretion of the <i>keymgmt</i> implementation.</p>
<p><b>EVP_KEYMGMT_do_all_provided()</b> traverses all key keymgmt implementations by all activated providers in the library context <i>libctx</i>, and for each of the implementations, calls <i>fn</i> with the implementation method and <i>data</i> as arguments.</p>
<p><b>EVP_KEYMGMT_gettable_params()</b> and <b>EVP_KEYMGMT_settable_params()</b> return a constant <b>OSSL_PARAM</b>(3) array that describes the names and types of key parameters that can be retrieved or set. <b>EVP_KEYMGMT_gettable_params()</b> is used by <b>EVP_PKEY_gettable_params</b>(3).</p>
<p><b>EVP_KEYMGMT_gen_gettable_params()</b> and <b>EVP_KEYMGMT_gen_settable_params()</b> return a constant <b>OSSL_PARAM</b>(3) array that describes the names and types of key generation parameters that can be retrieved or set via <b>EVP_PKEY_CTX_get_params</b>(3) or <b>EVP_PKEY_CTX_set_params</b>(3) respectively.</p> <h2>NOTES</h2>
<p><b>EVP_KEYMGMT_fetch()</b> may be called implicitly by other fetching functions, using the same library context and properties. Any other API that uses keys will typically do this.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_KEYMGMT_fetch()</b> returns a pointer to the key management implementation represented by an EVP_KEYMGMT object, or NULL on error.</p>
<p><b>EVP_KEYMGMT_up_ref()</b> returns 1 on success, or 0 on error.</p>
<p><b>EVP_KEYMGMT_names_do_all()</b> returns 1 if the callback was called for all names. A return value of 0 means that the callback was not called for any names.</p>
<p><b>EVP_KEYMGMT_free()</b> doesn't return any value.</p>
<p><b>EVP_KEYMGMT_get0_provider()</b> returns a pointer to a provider object, or NULL on error.</p>
<p><b>EVP_KEYMGMT_is_a()</b> returns 1 of <i>keymgmt</i> was identifiable, otherwise 0.</p>
<p><b>EVP_KEYMGMT_get0_name()</b> returns the algorithm name, or NULL on error.</p>
<p><b>EVP_KEYMGMT_get0_description()</b> returns a pointer to a description, or NULL if there isn't one.</p>
<p><b>EVP_KEYMGMT_gettable_params()</b>, <b>EVP_KEYMGMT_settable_params()</b>, <b>EVP_KEYMGMT_gen_gettable_params()</b> and <b>EVP_KEYMGMT_gen_settable_params()</b> return a constant <b>OSSL_PARAM</b>(3) array or NULL on error.</p> <h2>SEE ALSO</h2>
<p><b>EVP_MD_fetch</b>(3), <b>OSSL_LIB_CTX</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>EVP_KEYMGMT_gen_gettable_params()</b> was added in OpenSSL 3.4.0 All other functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
