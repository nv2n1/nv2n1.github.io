---
title: "EVP_KDF_settable_ctx_params(3)"
name: "evp_kdf_settable_ctx_params"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_kdf_settable_ctx_params/"
description: "EVP_KDF, EVP_KDF_fetch, EVP_KDF_free, EVP_KDF_up_ref, EVP_KDF_CTX, EVP_KDF_CTX_new, EVP_KDF_CTX_free, EVP_KDF_CTX_dup, EVP_KDF_CTX_reset, EVP_KDF_derive, EVP_KDF_CTX_set_SKEY, EVP_KDF_derive_SKEY, EVP_KDF_CTX_get_kdf_size, EVP_KDF_get0_provider, EVP_KDF_CTX_kdf, EVP_KDF_is_a, EVP_KDF_get0_name, EVP_KDF_names_do_all, EVP_KDF_get0_description, EVP_KDF_CTX_get_params, EVP_KDF_CTX_set_params, EVP_KDF_do_all_provided, EVP_KDF_get_params, EVP_KDF_gettable_params, EVP_KDF_gettable_ctx_params, EVP_KDF_settable_ctx_params, EVP_KDF_CTX_gettable_params, EVP_KDF_CTX_settable_params – EVP KDF routines"
---

<p>EVP_KDF, EVP_KDF_fetch, EVP_KDF_free, EVP_KDF_up_ref, EVP_KDF_CTX, EVP_KDF_CTX_new, EVP_KDF_CTX_free, EVP_KDF_CTX_dup, EVP_KDF_CTX_reset, EVP_KDF_derive, EVP_KDF_CTX_set_SKEY, EVP_KDF_derive_SKEY, EVP_KDF_CTX_get_kdf_size, EVP_KDF_get0_provider, EVP_KDF_CTX_kdf, EVP_KDF_is_a, EVP_KDF_get0_name, EVP_KDF_names_do_all, EVP_KDF_get0_description, EVP_KDF_CTX_get_params, EVP_KDF_CTX_set_params, EVP_KDF_do_all_provided, EVP_KDF_get_params, EVP_KDF_gettable_params, EVP_KDF_gettable_ctx_params, EVP_KDF_settable_ctx_params, EVP_KDF_CTX_gettable_params, EVP_KDF_CTX_settable_params - EVP KDF routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/kdf.h&gt;
 typedef struct evp_kdf_st EVP_KDF;
 typedef struct evp_kdf_ctx_st EVP_KDF_CTX;
 EVP_KDF_CTX *EVP_KDF_CTX_new(EVP_KDF *kdf);
 const EVP_KDF *EVP_KDF_CTX_kdf(EVP_KDF_CTX *ctx);
 void EVP_KDF_CTX_free(EVP_KDF_CTX *ctx);
 EVP_KDF_CTX *EVP_KDF_CTX_dup(const EVP_KDF_CTX *src);
 void EVP_KDF_CTX_reset(EVP_KDF_CTX *ctx);
 size_t EVP_KDF_CTX_get_kdf_size(EVP_KDF_CTX *ctx);
 int EVP_KDF_derive(EVP_KDF_CTX *ctx, unsigned char *key, size_t keylen,
                    const OSSL_PARAM params[]);
 int EVP_KDF_CTX_set_SKEY(EVP_KDF_CTX *ctx, EVP_SKEY *key, const char *paramname);
 EVP_SKEY *EVP_KDF_derive_SKEY(EVP_KDF_CTX *ctx, EVP_SKEYMGMT *mgmt,
                               const char *key_type, const char *propquery,
                               size_t keylen, const OSSL_PARAM params[]);
 int EVP_KDF_up_ref(EVP_KDF *kdf);
 void EVP_KDF_free(EVP_KDF *kdf);
 EVP_KDF *EVP_KDF_fetch(OSSL_LIB_CTX *libctx, const char *algorithm,
                        const char *properties);
 int EVP_KDF_is_a(const EVP_KDF *kdf, const char *name);
 const char *EVP_KDF_get0_name(const EVP_KDF *kdf);
 const char *EVP_KDF_get0_description(const EVP_KDF *kdf);
 const OSSL_PROVIDER *EVP_KDF_get0_provider(const EVP_KDF *kdf);
 void EVP_KDF_do_all_provided(OSSL_LIB_CTX *libctx,
                              void (*fn)(EVP_KDF *kdf, void *arg),
                              void *arg);
 int EVP_KDF_names_do_all(const EVP_KDF *kdf,
                          void (*fn)(const char *name, void *data),
                          void *data);
 int EVP_KDF_get_params(EVP_KDF *kdf, OSSL_PARAM params[]);
 int EVP_KDF_CTX_get_params(EVP_KDF_CTX *ctx, OSSL_PARAM params[]);
 int EVP_KDF_CTX_set_params(EVP_KDF_CTX *ctx, const OSSL_PARAM params[]);
 const OSSL_PARAM *EVP_KDF_gettable_params(const EVP_KDF *kdf);
 const OSSL_PARAM *EVP_KDF_gettable_ctx_params(const EVP_KDF *kdf);
 const OSSL_PARAM *EVP_KDF_settable_ctx_params(const EVP_KDF *kdf);
 const OSSL_PARAM *EVP_KDF_CTX_gettable_params(const EVP_KDF *kdf);
 const OSSL_PARAM *EVP_KDF_CTX_settable_params(const EVP_KDF *kdf);
 const OSSL_PROVIDER *EVP_KDF_get0_provider(const EVP_KDF *kdf);</code></pre><h2>DESCRIPTION</h2>
<p>The EVP KDF routines are a high-level interface to Key Derivation Function algorithms and should be used instead of algorithm-specific functions.</p>
<p>After creating a <b>EVP_KDF_CTX</b> for the required algorithm using <b>EVP_KDF_CTX_new()</b>, inputs to the algorithm are supplied either by passing them as part of the <b>EVP_KDF_derive()</b> or <b>EVP_KDF_derive_SKEY()</b> call or using calls to <b>EVP_KDF_CTX_set_params()</b> or <b>EVP_KDF_CTX_set_SKEY()</b> before calling <b>EVP_KDF_derive()</b> or <b>EVP_KDF_derive_SKEY()</b> to derive the key.</p> <h3>Types</h3>
<p><b>EVP_KDF</b> is a type that holds the implementation of a KDF.</p>
<p><b>EVP_KDF_CTX</b> is a context type that holds the algorithm inputs.</p> <h3>Algorithm implementation fetching</h3>
<p><b>EVP_KDF_fetch()</b> fetches an implementation of a KDF <i>algorithm</i>, given a library context <i>libctx</i> and a set of <i>properties</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information.</p>
<p>See &quot;Key Derivation Function (KDF)&quot; in <b>OSSL_PROVIDER-default</b>(7) for the lists of algorithms supported by the default provider.</p>
<p>The returned value must eventually be freed with <b>EVP_KDF_free</b>(3).</p>
<p><b>EVP_KDF_up_ref()</b> increments the reference count of an already fetched KDF.</p>
<p><b>EVP_KDF_free()</b> frees a fetched algorithm. NULL is a valid parameter, for which this function is a no-op.</p> <h3>Context manipulation functions</h3>
<p><b>EVP_KDF_CTX_new()</b> creates a new context for the KDF implementation <i>kdf</i>.</p>
<p><b>EVP_KDF_CTX_free()</b> frees up the context <i>ctx</i>. If <i>ctx</i> is NULL, nothing is done.</p>
<p><b>EVP_KDF_CTX_kdf()</b> returns the <b>EVP_KDF</b> associated with the context <i>ctx</i>.</p> <h3>Computing functions</h3>
<p><b>EVP_KDF_CTX_reset()</b> resets the context to the default state as if the context had just been created.</p>
<p><b>EVP_KDF_derive()</b> processes any parameters in <i>Params</i> and then derives <i>keylen</i> bytes of key material and places it in the <i>key</i> buffer. If the algorithm produces a fixed amount of output then an error will occur unless the <i>keylen</i> parameter is equal to that output size, as returned by <b>EVP_KDF_CTX_get_kdf_size()</b>.</p>
<p><b>EVP_KDF_derive_SKEY()</b> behaves similarly except it returns an <b>EVP_SKEY</b> object. If the <i>skeymgmt</i> argument is explicitly passed, it will be used for the generated key. If the <i>skeymgmt</i> argument is NULL, the <i>key_type</i> and <i>propquery</i> will be used for fetching the <b>EVP_SKEYMGMT</b> object linked to the key. If the KDF doesn't support dealing with opaque keys or the passed <b>EVP_SKEYMGMT</b> is from a different provider than the KDF method, the operation will try to perform export/import through the raw format.</p>
<p><b>EVP_KDF_CTX_set_SKEY()</b> allows setting an skey object as the input parameter for the derivation functions. As different KDFs may accept several parameters as key names, we can specify the particular parameter name we set. If null is passed, the parameter <b>OSSL_KDF_PARAM_KEY</b> is implied. It is used when the input key is represented by <b>EVP_SKEY</b> rather than raw bytes.</p>
<p><b>EVP_KDF_get_params()</b> retrieves details about the implementation <i>kdf</i>. The set of parameters given with <i>params</i> determine exactly what parameters should be retrieved. Note that a parameter that is unknown in the underlying context is simply ignored.</p>
<p><b>EVP_KDF_CTX_get_params()</b> retrieves chosen parameters, given the context <i>ctx</i> and its underlying context. The set of parameters given with <i>params</i> determine exactly what parameters should be retrieved. Note that a parameter that is unknown in the underlying context is simply ignored.</p>
<p><b>EVP_KDF_CTX_set_params()</b> passes chosen parameters to the underlying context, given a context <i>ctx</i>. The set of parameters given with <i>params</i> determine exactly what parameters are passed down. Note that a parameter that is unknown in the underlying context is simply ignored. Also, what happens when a needed parameter isn't passed down is defined by the implementation.</p>
<p><b>EVP_KDF_gettable_params()</b> returns an <b>OSSL_PARAM</b>(3) array that describes the retrievable and settable parameters. <b>EVP_KDF_gettable_params()</b> returns parameters that can be used with <b>EVP_KDF_get_params()</b>.</p>
<p><b>EVP_KDF_gettable_ctx_params()</b> and <b>EVP_KDF_CTX_gettable_params()</b> return constant <b>OSSL_PARAM</b>(3) arrays that describe the retrievable parameters that can be used with <b>EVP_KDF_CTX_get_params()</b>. <b>EVP_KDF_gettable_ctx_params()</b> returns the parameters that can be retrieved from the algorithm, whereas <b>EVP_KDF_CTX_gettable_params()</b> returns the parameters that can be retrieved in the context's current state.</p>
<p><b>EVP_KDF_settable_ctx_params()</b> and <b>EVP_KDF_CTX_settable_params()</b> return constant <b>OSSL_PARAM</b>(3) arrays that describe the settable parameters that can be used with <b>EVP_KDF_CTX_set_params()</b>. <b>EVP_KDF_settable_ctx_params()</b> returns the parameters that can be retrieved from the algorithm, whereas <b>EVP_KDF_CTX_settable_params()</b> returns the parameters that can be retrieved in the context's current state.</p> <h3>Information functions</h3>
<p><b>EVP_KDF_CTX_get_kdf_size()</b> returns the output size if the algorithm produces a fixed amount of output and <b>SIZE_MAX</b> otherwise. If an error occurs then 0 is returned. For some algorithms an error may result if input parameters necessary to calculate a fixed output size have not yet been supplied.</p>
<p><b>EVP_KDF_is_a()</b> returns 1 if <i>kdf</i> is an implementation of an algorithm that's identifiable with <i>name</i>, otherwise 0.</p>
<p><b>EVP_KDF_get0_provider()</b> returns the provider that holds the implementation of the given <i>kdf</i>.</p>
<p><b>EVP_KDF_do_all_provided()</b> traverses all KDF implemented by all activated providers in the given library context <i>libctx</i>, and for each of the implementations, calls the given function <i>fn</i> with the implementation method and the given <i>arg</i> as argument.</p>
<p><b>EVP_KDF_get0_name()</b> return the name of the given KDF. For fetched KDFs with multiple names, only one of them is returned; it's recommended to use <b>EVP_KDF_names_do_all()</b> instead.</p>
<p><b>EVP_KDF_names_do_all()</b> traverses all names for <i>kdf</i>, and calls <i>fn</i> with each name and <i>data</i>.</p>
<p><b>EVP_KDF_get0_description()</b> returns a description of the <i>kdf</i>, meant for display and human consumption. The description is at the discretion of the <i>kdf</i> implementation.</p> <h2>PARAMETERS</h2>
<p>The standard parameter names are:</p>
<dl> 
<dt>&quot;pass&quot; (<b>OSSL_KDF_PARAM_PASSWORD</b>) &lt;octet string&gt;</dt> 
<dd>Some KDF implementations require a password. For those KDF implementations that support it, this parameter sets the password.</dd> 
<dt>&quot;salt&quot; (<b>OSSL_KDF_PARAM_SALT</b>) &lt;octet string&gt;</dt> 
<dd>Some KDF implementations can take a non-secret unique cryptographic salt. For those KDF implementations that support it, this parameter sets the salt. <p>The default value, if any, is implementation dependent.</p> </dd> 
<dt>&quot;iter&quot; (<b>OSSL_KDF_PARAM_ITER</b>) &lt;unsigned integer&gt;</dt> 
<dd>Some KDF implementations require an iteration count. For those KDF implementations that support it, this parameter sets the iteration count. <p>The default value, if any, is implementation dependent.</p> </dd> 
<dt>&quot;properties&quot; (<b>OSSL_KDF_PARAM_PROPERTIES</b>) &lt;UTF8 string&gt;</dt> 
 
<dt>&quot;mac&quot; (<b>OSSL_KDF_PARAM_MAC</b>) &lt;UTF8 string&gt;</dt> 
 
<dt>&quot;digest&quot; (<b>OSSL_KDF_PARAM_DIGEST</b>) &lt;UTF8 string&gt;</dt> 
 
<dt>&quot;cipher&quot; (<b>OSSL_KDF_PARAM_CIPHER</b>) &lt;UTF8 string&gt;</dt> 
<dd>For KDF implementations that use an underlying computation MAC, digest or cipher, these parameters set what the algorithm should be. <p>The value is always the name of the intended algorithm, or the properties.</p> <p>Note that not all algorithms may support all possible underlying implementations.</p> </dd> 
<dt>&quot;key&quot; (<b>OSSL_KDF_PARAM_KEY</b>) &lt;octet string&gt;</dt> 
<dd>Some KDF implementations require a key. For those KDF implementations that support it, this octet string parameter sets the key.</dd> 
<dt>&quot;info&quot; (<b>OSSL_KDF_PARAM_INFO</b>) &lt;octet string&gt;</dt> 
<dd>Some KDF implementations, such as <b>EVP_KDF-HKDF</b>(7), take an 'info' parameter for binding the derived key material to application- and context-specific information. This parameter sets the info, fixed info, other info or shared info argument. You can specify this parameter multiple times, and each instance will be concatenated to form the final value.</dd> 
<dt>&quot;maclen&quot; (<b>OSSL_KDF_PARAM_MAC_SIZE</b>) &lt;unsigned integer&gt;</dt> 
<dd>Used by implementations that use a MAC with a variable output size (KMAC). For those KDF implementations that support it, this parameter sets the MAC output size. <p>The default value, if any, is implementation dependent. The length must never exceed what can be given with a <b>size_t</b>.</p> </dd> 
<dt>&quot;maxmem_bytes&quot; (<b>OSSL_KDF_PARAM_SCRYPT_MAXMEM</b>) &lt;unsigned integer&gt;</dt> 
<dd>Memory-hard password-based KDF algorithms, such as scrypt, use an amount of memory that depends on the load factors provided as input. For those KDF implementations that support it, this <b>uint64_t</b> parameter sets an upper limit on the amount of memory that may be consumed while performing a key derivation. If this memory usage limit is exceeded because the load factors are chosen too high, the key derivation will fail. <p>The default value is implementation dependent. The memory size must never exceed what can be given with a <b>size_t</b>.</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>EVP_KDF_fetch()</b> returns a pointer to a newly fetched <b>EVP_KDF</b>, or NULL if allocation failed.</p>
<p><b>EVP_KDF_get0_provider()</b> returns a pointer to the provider for the KDF, or NULL on error.</p>
<p><b>EVP_KDF_up_ref()</b> returns 1 on success, 0 on error.</p>
<p><b>EVP_KDF_CTX_new()</b> returns either the newly allocated <b>EVP_KDF_CTX</b> structure or NULL if an error occurred.</p>
<p><b>EVP_KDF_CTX_free()</b> and <b>EVP_KDF_CTX_reset()</b> do not return a value.</p>
<p><b>EVP_KDF_CTX_get_kdf_size()</b> returns the output size. <b>SIZE_MAX</b> is returned to indicate that the algorithm produces a variable amount of output; 0 to indicate failure.</p>
<p><b>EVP_KDF_get0_name()</b> returns the name of the KDF, or NULL on error.</p>
<p><b>EVP_KDF_names_do_all()</b> returns 1 if the callback was called for all names. A return value of 0 means that the callback was not called for any names.</p>
<p><b>EVP_KDF_derive_SKEY()</b> returns the <b>EVP_SKEY</b> object on success or NULL on failure.</p>
<p>The remaining functions return 1 for success and 0 for failure.</p> <h2>NOTES</h2>
<p>The KDF life-cycle is described in <b>life_cycle-kdf</b>(7). In the future, the transitions described there will be enforced. When this is done, it will not be considered a breaking change to the API.</p> <h2>SEE ALSO</h2>
<p>&quot;Key Derivation Function (KDF)&quot; in <b>OSSL_PROVIDER-default</b>(7), <b>life_cycle-kdf</b>(7).</p> <h2>HISTORY</h2>
<p>This functionality was added in OpenSSL 3.0.</p>
<p><b>EVP_KDF_derive_SKEY()</b> and <b>EVP_KDF_CTX_set_SKEY()</b> functions were introduced in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
