---
title: "EVP_KEM_settable_ctx_params(3)"
name: "evp_kem_settable_ctx_params"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_kem_settable_ctx_params/"
description: "EVP_KEM_fetch, EVP_KEM_free, EVP_KEM_up_ref, EVP_KEM_get0_name, EVP_KEM_is_a, EVP_KEM_get0_provider, EVP_KEM_do_all_provided, EVP_KEM_names_do_all, EVP_KEM_get0_description, EVP_KEM_gettable_ctx_params, EVP_KEM_settable_ctx_params – Functions to manage EVP_KEM algorithm objects"
---

<p>EVP_KEM_fetch, EVP_KEM_free, EVP_KEM_up_ref, EVP_KEM_get0_name, EVP_KEM_is_a, EVP_KEM_get0_provider, EVP_KEM_do_all_provided, EVP_KEM_names_do_all, EVP_KEM_get0_description, EVP_KEM_gettable_ctx_params, EVP_KEM_settable_ctx_params - Functions to manage EVP_KEM algorithm objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 EVP_KEM *EVP_KEM_fetch(OSSL_LIB_CTX *ctx, const char *algorithm,
                        const char *properties);
 void EVP_KEM_free(EVP_KEM *kem);
 int EVP_KEM_up_ref(EVP_KEM *kem);
 const char *EVP_KEM_get0_name(const EVP_KEM *kem);
 int EVP_KEM_is_a(const EVP_KEM *kem, const char *name);
 OSSL_PROVIDER *EVP_KEM_get0_provider(const EVP_KEM *kem);
 void EVP_KEM_do_all_provided(OSSL_LIB_CTX *libctx,
                              void (*fn)(EVP_KEM *kem, void *arg), void *arg);
 int EVP_KEM_names_do_all(const EVP_KEM *kem,
                          void (*fn)(const char *name, void *data), void *data);
 const char *EVP_KEM_get0_description(const EVP_KEM *kem);
 const OSSL_PARAM *EVP_KEM_gettable_ctx_params(const EVP_KEM *kem);
 const OSSL_PARAM *EVP_KEM_settable_ctx_params(const EVP_KEM *kem);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_KEM_fetch()</b> fetches the implementation for the given <b>algorithm</b> from any provider offering it, within the criteria given by the <b>properties</b> and in the scope of the given library context <b>ctx</b> (see <b>OSSL_LIB_CTX</b>(3)). The algorithm will be one offering functions for performing asymmetric kem related tasks such as key encapsulation and decapsulation. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information.</p>
<p>The returned value must eventually be freed with <b>EVP_KEM_free()</b>.</p>
<p><b>EVP_KEM_free()</b> decrements the reference count for the <b>EVP_KEM</b> structure. Typically this structure will have been obtained from an earlier call to <b>EVP_KEM_fetch()</b>. If the reference count drops to 0 then the structure is freed. If the argument is NULL, nothing is done.</p>
<p><b>EVP_KEM_up_ref()</b> increments the reference count for an <b>EVP_KEM</b> structure.</p>
<p><b>EVP_KEM_is_a()</b> returns 1 if <i>kem</i> is an implementation of an algorithm that's identifiable with <i>name</i>, otherwise 0.</p>
<p><b>EVP_KEM_get0_provider()</b> returns the provider that <i>kem</i> was fetched from.</p>
<p><b>EVP_KEM_do_all_provided()</b> traverses all EVP_KEMs implemented by all activated providers in the given library context <i>libctx</i>, and for each of the implementations, calls the given function <i>fn</i> with the implementation method and the given <i>arg</i> as argument.</p>
<p><b>EVP_KEM_get0_name()</b> returns the algorithm name from the provided implementation for the given <i>kem</i>. Note that the <i>kem</i> may have multiple synonyms associated with it. In this case the first name from the algorithm definition is returned. Ownership of the returned string is retained by the <i>kem</i> object and should not be freed by the caller.</p>
<p><b>EVP_KEM_names_do_all()</b> traverses all names for <i>kem</i>, and calls <i>fn</i> with each name and <i>data</i>.</p>
<p><b>EVP_KEM_get0_description()</b> returns a description of the <i>kem</i>, meant for display and human consumption. The description is at the discretion of the <i>kem</i> implementation.</p>
<p><b>EVP_KEM_gettable_ctx_params()</b> and <b>EVP_KEM_settable_ctx_params()</b> return a constant <b>OSSL_PARAM</b>(3) array that describes the names and types of key parameters that can be retrieved or set by a key encapsulation algorithm using <b>EVP_PKEY_CTX_get_params</b>(3) and <b>EVP_PKEY_CTX_set_params</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>EVP_KEM_fetch()</b> returns a pointer to an <b>EVP_KEM</b> for success or <b>NULL</b> for failure.</p>
<p><b>EVP_KEM_up_ref()</b> returns 1 for success or 0 otherwise.</p>
<p><b>EVP_KEM_names_do_all()</b> returns 1 if the callback was called for all names. A return value of 0 means that the callback was not called for any names.</p>
<p><b>EVP_KEM_gettable_ctx_params()</b> and <b>EVP_KEM_settable_ctx_params()</b> return a constant <b>OSSL_PARAM</b>(3) array or NULL on error.</p> <h2>SEE ALSO</h2>
<p>&quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7), <b>OSSL_PROVIDER</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
