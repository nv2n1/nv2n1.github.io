---
title: "EVP_RAND_STATE_UNINITIALISED(3)"
name: "evp_rand_state_uninitialised"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_rand_state_uninitialised/"
description: "EVP_RAND, EVP_RAND_fetch, EVP_RAND_free, EVP_RAND_up_ref, EVP_RAND_CTX, EVP_RAND_CTX_new, EVP_RAND_CTX_free, EVP_RAND_CTX_up_ref, EVP_RAND_instantiate, EVP_RAND_uninstantiate, EVP_RAND_generate, EVP_RAND_reseed, EVP_RAND_nonce, EVP_RAND_enable_locking, EVP_RAND_verify_zeroization, EVP_RAND_get_strength, EVP_RAND_get_state, EVP_RAND_get0_provider, EVP_RAND_CTX_get0_rand, EVP_RAND_is_a, EVP_RAND_get0_name, EVP_RAND_names_do_all, EVP_RAND_get0_description, EVP_RAND_CTX_get_params, EVP_RAND_CTX_set_params, EVP_RAND_do_all_provided, EVP_RAND_get_params, EVP_RAND_gettable_ctx_params, EVP_RAND_settable_ctx_params, EVP_RAND_CTX_gettable_params, EVP_RAND_CTX_settable_params, EVP_RAND_gettable_params, EVP_RAND_STATE_UNINITIALISED, EVP_RAND_STATE_READY, EVP_RAND_STATE_ERROR – EVP RAND routines"
---

<p>EVP_RAND, EVP_RAND_fetch, EVP_RAND_free, EVP_RAND_up_ref, EVP_RAND_CTX, EVP_RAND_CTX_new, EVP_RAND_CTX_free, EVP_RAND_CTX_up_ref, EVP_RAND_instantiate, EVP_RAND_uninstantiate, EVP_RAND_generate, EVP_RAND_reseed, EVP_RAND_nonce, EVP_RAND_enable_locking, EVP_RAND_verify_zeroization, EVP_RAND_get_strength, EVP_RAND_get_state, EVP_RAND_get0_provider, EVP_RAND_CTX_get0_rand, EVP_RAND_is_a, EVP_RAND_get0_name, EVP_RAND_names_do_all, EVP_RAND_get0_description, EVP_RAND_CTX_get_params, EVP_RAND_CTX_set_params, EVP_RAND_do_all_provided, EVP_RAND_get_params, EVP_RAND_gettable_ctx_params, EVP_RAND_settable_ctx_params, EVP_RAND_CTX_gettable_params, EVP_RAND_CTX_settable_params, EVP_RAND_gettable_params, EVP_RAND_STATE_UNINITIALISED, EVP_RAND_STATE_READY, EVP_RAND_STATE_ERROR - EVP RAND routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 typedef struct evp_rand_st EVP_RAND;
 typedef struct evp_rand_ctx_st EVP_RAND_CTX;
 EVP_RAND *EVP_RAND_fetch(OSSL_LIB_CTX *libctx, const char *algorithm,
                        const char *properties);
 int EVP_RAND_up_ref(EVP_RAND *rand);
 void EVP_RAND_free(EVP_RAND *rand);
 EVP_RAND_CTX *EVP_RAND_CTX_new(EVP_RAND *rand, EVP_RAND_CTX *parent);
 void EVP_RAND_CTX_free(EVP_RAND_CTX *ctx);
 int EVP_RAND_CTX_up_ref(EVP_RAND_CTX *ctx);
 EVP_RAND *EVP_RAND_CTX_get0_rand(EVP_RAND_CTX *ctx);
 int EVP_RAND_get_params(EVP_RAND *rand, OSSL_PARAM params[]);
 int EVP_RAND_CTX_get_params(EVP_RAND_CTX *ctx, OSSL_PARAM params[]);
 int EVP_RAND_CTX_set_params(EVP_RAND_CTX *ctx, const OSSL_PARAM params[]);
 const OSSL_PARAM *EVP_RAND_gettable_params(const EVP_RAND *rand);
 const OSSL_PARAM *EVP_RAND_gettable_ctx_params(const EVP_RAND *rand);
 const OSSL_PARAM *EVP_RAND_settable_ctx_params(const EVP_RAND *rand);
 const OSSL_PARAM *EVP_RAND_CTX_gettable_params(EVP_RAND_CTX *ctx);
 const OSSL_PARAM *EVP_RAND_CTX_settable_params(EVP_RAND_CTX *ctx);
 const char *EVP_RAND_get0_name(const EVP_RAND *rand);
 const char *EVP_RAND_get0_description(const EVP_RAND *rand);
 int EVP_RAND_is_a(const EVP_RAND *rand, const char *name);
 const OSSL_PROVIDER *EVP_RAND_get0_provider(const EVP_RAND *rand);
 void EVP_RAND_do_all_provided(OSSL_LIB_CTX *libctx,
                               void (*fn)(EVP_RAND *rand, void *arg),
                               void *arg);
 int EVP_RAND_names_do_all(const EVP_RAND *rand,
                           void (*fn)(const char *name, void *data),
                           void *data);
 int EVP_RAND_instantiate(EVP_RAND_CTX *ctx, unsigned int strength,
                          int prediction_resistance,
                          const unsigned char *pstr, size_t pstr_len,
                          const OSSL_PARAM params[]);
 int EVP_RAND_uninstantiate(EVP_RAND_CTX *ctx);
 int EVP_RAND_generate(EVP_RAND_CTX *ctx, unsigned char *out, size_t outlen,
                       unsigned int strength, int prediction_resistance,
                       const unsigned char *addin, size_t addin_len);
 int EVP_RAND_reseed(EVP_RAND_CTX *ctx, int prediction_resistance,
                     const unsigned char *ent, size_t ent_len,
                     const unsigned char *addin, size_t addin_len);
 int EVP_RAND_nonce(EVP_RAND_CTX *ctx, unsigned char *out, size_t outlen);
 int EVP_RAND_enable_locking(EVP_RAND_CTX *ctx);
 int EVP_RAND_verify_zeroization(EVP_RAND_CTX *ctx);
 unsigned int EVP_RAND_get_strength(EVP_RAND_CTX *ctx);
 int EVP_RAND_get_state(EVP_RAND_CTX *ctx);
 #define EVP_RAND_STATE_UNINITIALISED    0
 #define EVP_RAND_STATE_READY            1
 #define EVP_RAND_STATE_ERROR            2</code></pre><h2>DESCRIPTION</h2>
<p>The EVP RAND routines are a high-level interface to random number generators both deterministic and not. If you just want to generate random bytes then you don't need to use these functions: just call <b>RAND_bytes()</b> or <b>RAND_priv_bytes()</b>. If you want to do more, these calls should be used instead of the older RAND functions.</p>
<p>After creating a <b>EVP_RAND_CTX</b> for the required algorithm using <b>EVP_RAND_CTX_new()</b>, inputs to the algorithm are supplied either by passing them as part of the <b>EVP_RAND_instantiate()</b> call or using calls to <b>EVP_RAND_CTX_set_params()</b> before calling <b>EVP_RAND_instantiate()</b>. Finally, call <b>EVP_RAND_generate()</b> to produce cryptographically secure random bytes.</p> <h3>Types</h3>
<p><b>EVP_RAND</b> is a type that holds the implementation of a RAND.</p>
<p><b>EVP_RAND_CTX</b> is a context type that holds the algorithm inputs. <b>EVP_RAND_CTX</b> structures are reference counted.</p> <h3>Algorithm implementation fetching</h3>
<p><b>EVP_RAND_fetch()</b> fetches an implementation of a RAND <i>algorithm</i>, given a library context <i>libctx</i> and a set of <i>properties</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information.</p>
<p>The returned value must eventually be freed with <b>EVP_RAND_free</b>(3).</p>
<p><b>EVP_RAND_up_ref()</b> increments the reference count of an already fetched RAND.</p>
<p><b>EVP_RAND_free()</b> frees a fetched algorithm. NULL is a valid parameter, for which this function is a no-op.</p> <h3>Context manipulation functions</h3>
<p><b>EVP_RAND_CTX_new()</b> creates a new context for the RAND implementation <i>rand</i>. If not NULL, <i>parent</i> specifies the seed source for this implementation. Not all random number generators need to have a seed source specified. If a parent is required, a NULL <i>parent</i> will utilise the operating system entropy sources. It is recommended to minimise the number of random number generators that rely on the operating system for their randomness because this is often scarce.</p>
<p><b>EVP_RAND_CTX_free()</b> frees up the context <i>ctx</i>. If <i>ctx</i> is NULL, nothing is done.</p>
<p><b>EVP_RAND_CTX_get0_rand()</b> returns the <b>EVP_RAND</b> associated with the context <i>ctx</i>.</p> <h3>Random Number Generator Functions</h3>
<p><b>EVP_RAND_instantiate()</b> processes any parameters in <i>params</i> and then instantiates the RAND <i>ctx</i> with a minimum security strength of &lt;strength&gt; and personalisation string <i>pstr</i> of length &lt;pstr_len&gt;. If <i>prediction_resistance</i> is specified, fresh entropy from a live source will be sought. This call operates as per NIST SP 800-90A and SP 800-90C.</p>
<p><b>EVP_RAND_uninstantiate()</b> uninstantiates the RAND <i>ctx</i> as per NIST SP 800-90A and SP 800-90C. Subsequent to this call, the RAND cannot be used to generate bytes. It can only be freed or instantiated again.</p>
<p><b>EVP_RAND_generate()</b> produces random bytes from the RAND <i>ctx</i> with the additional input <i>addin</i> of length <i>addin_len</i>. The bytes produced will meet the security <i>strength</i>. If <i>prediction_resistance</i> is specified, fresh entropy from a live source will be sought. This call operates as per NIST SP 800-90A and SP 800-90C.</p>
<p><b>EVP_RAND_reseed()</b> reseeds the RAND with new entropy. Entropy <i>ent</i> of length <i>ent_len</i> bytes can be supplied as can additional input <i>addin</i> of length <i>addin_len</i> bytes. In the FIPS provider, both are treated as additional input as per NIST SP-800-90Ar1, Sections 9.1 and 9.2. Additional seed material is also drawn from the RAND's parent or the operating system. If <i>prediction_resistance</i> is specified, fresh entropy from a live source will be sought. This call operates as per NIST SP 800-90A and SP 800-90C.</p>
<p><b>EVP_RAND_nonce()</b> creates a nonce in <i>out</i> of length <i>outlen</i> bytes from the RAND <i>ctx</i>.</p>
<p><b>EVP_RAND_enable_locking()</b> enables locking for the RAND <i>ctx</i> and all of its parents. After this <i>ctx</i> will operate in a thread safe manner, albeit more slowly. This function is not itself thread safe if called with the same <i>ctx</i> from multiple threads. Typically locking should be enabled before a <i>ctx</i> is shared across multiple threads.</p>
<p><b>EVP_RAND_get_params()</b> retrieves details about the implementation <i>rand</i>. The set of parameters given with <i>params</i> determine exactly what parameters should be retrieved. Note that a parameter that is unknown in the underlying context is simply ignored.</p>
<p><b>EVP_RAND_CTX_get_params()</b> retrieves chosen parameters, given the context <i>ctx</i> and its underlying context. The set of parameters given with <i>params</i> determine exactly what parameters should be retrieved. Note that a parameter that is unknown in the underlying context is simply ignored.</p>
<p><b>EVP_RAND_CTX_set_params()</b> passes chosen parameters to the underlying context, given a context <i>ctx</i>. The set of parameters given with <i>params</i> determine exactly what parameters are passed down. Note that a parameter that is unknown in the underlying context is simply ignored. Also, what happens when a needed parameter isn't passed down is defined by the implementation.</p>
<p><b>EVP_RAND_gettable_params()</b> returns an <b>OSSL_PARAM</b>(3) array that describes the retrievable and settable parameters. <b>EVP_RAND_gettable_params()</b> returns parameters that can be used with <b>EVP_RAND_get_params()</b>.</p>
<p><b>EVP_RAND_gettable_ctx_params()</b> and <b>EVP_RAND_CTX_gettable_params()</b> return constant <b>OSSL_PARAM</b>(3) arrays that describe the retrievable parameters that can be used with <b>EVP_RAND_CTX_get_params()</b>. <b>EVP_RAND_gettable_ctx_params()</b> returns the parameters that can be retrieved from the algorithm, whereas <b>EVP_RAND_CTX_gettable_params()</b> returns the parameters that can be retrieved in the context's current state.</p>
<p><b>EVP_RAND_settable_ctx_params()</b> and <b>EVP_RAND_CTX_settable_params()</b> return constant <b>OSSL_PARAM</b>(3) arrays that describe the settable parameters that can be used with <b>EVP_RAND_CTX_set_params()</b>. <b>EVP_RAND_settable_ctx_params()</b> returns the parameters that can be retrieved from the algorithm, whereas <b>EVP_RAND_CTX_settable_params()</b> returns the parameters that can be retrieved in the context's current state.</p> <h3>Information functions</h3>
<p><b>EVP_RAND_get_strength()</b> returns the security strength of the RAND <i>ctx</i>.</p>
<p><b>EVP_RAND_get_state()</b> returns the current state of the RAND <i>ctx</i>. States defined by the OpenSSL RNGs are:</p>
<ul> <li>EVP_RAND_STATE_UNINITIALISED: this RNG is currently uninitialised. The instantiate call will change this to the ready state.</li> <li>EVP_RAND_STATE_READY: this RNG is currently ready to generate output.</li> <li>EVP_RAND_STATE_ERROR: this RNG is in an error state.</li>
</ul>
<p><b>EVP_RAND_is_a()</b> returns 1 if <i>rand</i> is an implementation of an algorithm that's identifiable with <i>name</i>, otherwise 0.</p>
<p><b>EVP_RAND_get0_provider()</b> returns the provider that holds the implementation of the given <i>rand</i>.</p>
<p><b>EVP_RAND_do_all_provided()</b> traverses all RAND implemented by all activated providers in the given library context <i>libctx</i>, and for each of the implementations, calls the given function <i>fn</i> with the implementation method and the given <i>arg</i> as argument.</p>
<p><b>EVP_RAND_get0_name()</b> returns the canonical name of <i>rand</i>.</p>
<p><b>EVP_RAND_names_do_all()</b> traverses all names for <i>rand</i>, and calls <i>fn</i> with each name and <i>data</i>.</p>
<p><b>EVP_RAND_get0_description()</b> returns a description of the rand, meant for display and human consumption. The description is at the discretion of the rand implementation.</p>
<p><b>EVP_RAND_verify_zeroization()</b> confirms if the internal DRBG state is currently zeroed. This is used by the FIPS provider to support the mandatory self tests.</p> <h2>PARAMETERS</h2>
<p>The standard parameter names are:</p>
<dl> 
<dt>&quot;state&quot; (<b>OSSL_RAND_PARAM_STATE</b>) &lt;integer&gt;</dt> 
<dd>Returns the state of the random number generator.</dd> 
<dt>&quot;strength&quot; (<b>OSSL_RAND_PARAM_STRENGTH</b>) &lt;unsigned integer&gt;</dt> 
<dd>Returns the bit strength of the random number generator.</dd> 
<dt>&quot;fips-indicator&quot; (<b>OSSL_RAND_PARAM_FIPS_APPROVED_INDICATOR</b>) &lt;integer&gt;</dt> 
<dd>A getter that returns 1 if the operation is FIPS approved, or 0 otherwise. This option is used by the OpenSSL FIPS provider and is not supported by all EVP_RAND sources.</dd>
</dl>
<p>For rands that are also deterministic random bit generators (DRBGs), these additional parameters are recognised. Not all parameters are relevant to, or are understood by all DRBG rands:</p>
<dl> 
<dt>&quot;reseed_requests&quot; (<b>OSSL_DRBG_PARAM_RESEED_REQUESTS</b>) &lt;unsigned integer&gt;</dt> 
<dd>Reads or set the number of generate requests before reseeding the associated RAND ctx.</dd> 
<dt>&quot;reseed_time_interval&quot; (<b>OSSL_DRBG_PARAM_RESEED_TIME_INTERVAL</b>) &lt;integer&gt;</dt> 
<dd>Reads or set the number of elapsed seconds before reseeding the associated RAND ctx.</dd> 
<dt>&quot;max_request&quot; (<b>OSSL_RAND_PARAM_MAX_REQUEST</b>) &lt;unsigned integer&gt;</dt> 
<dd>Specifies the maximum number of bytes that can be generated in a single call to OSSL_FUNC_rand_generate.</dd> 
<dt>&quot;min_entropylen&quot; (<b>OSSL_DRBG_PARAM_MIN_ENTROPYLEN</b>) &lt;unsigned integer&gt;</dt> 
 
<dt>&quot;max_entropylen&quot; (<b>OSSL_DRBG_PARAM_MAX_ENTROPYLEN</b>) &lt;unsigned integer&gt;</dt> 
<dd>Specify the minimum and maximum number of bytes of random material that can be used to seed the DRBG.</dd> 
<dt>&quot;min_noncelen&quot; (<b>OSSL_DRBG_PARAM_MIN_NONCELEN</b>) &lt;unsigned integer&gt;</dt> 
 
<dt>&quot;max_noncelen&quot; (<b>OSSL_DRBG_PARAM_MAX_NONCELEN</b>) &lt;unsigned integer&gt;</dt> 
<dd>Specify the minimum and maximum number of bytes of nonce that can be used to seed the DRBG.</dd> 
<dt>&quot;max_perslen&quot; (<b>OSSL_DRBG_PARAM_MAX_PERSLEN</b>) &lt;unsigned integer&gt;</dt> 
 
<dt>&quot;max_adinlen&quot; (<b>OSSL_DRBG_PARAM_MAX_ADINLEN</b>) &lt;unsigned integer&gt;</dt> 
<dd>Specify the minimum and maximum number of bytes of personalisation string that can be used with the DRBG.</dd> 
<dt>&quot;reseed_counter&quot; (<b>OSSL_DRBG_PARAM_RESEED_COUNTER</b>) &lt;unsigned integer&gt;</dt> 
<dd>Specifies the number of times the DRBG has been seeded or reseeded.</dd> 
<dt>&quot;properties&quot; (<b>OSSL_RAND_PARAM_PROPERTIES</b>) &lt;UTF8 string&gt;</dt> 
 
<dt>&quot;digest&quot; (<b>OSSL_RAND_PARAM_DIGEST</b>) &lt;UTF8 string&gt;</dt> 
 
<dt>&quot;cipher&quot; (<b>OSSL_RAND_PARAM_CIPHER</b>) &lt;UTF8 string&gt;</dt> 
<dd>For RAND implementations that use an underlying digest or cipher, these parameters set what the algorithm should be. <p>The value is always the name of the intended algorithm, or the properties in the case of <b>OSSL_RAND_PARAM_PROPERTIES</b>.</p> </dd>
</dl> <h2>NOTES</h2>
<p>The use of a nonzero value for the <i>prediction_resistance</i> argument to <b>EVP_RAND_instantiate()</b>, <b>EVP_RAND_generate()</b> or <b>EVP_RAND_reseed()</b> should be used sparingly. In the default setup, this will cause all public and private DRBGs to be reseeded on next use. Since, by default, public and private DRBGs are allocated on a per thread basis, this can result in significant overhead for highly multi-threaded applications. For normal use-cases, the default &quot;reseed_requests&quot; and &quot;reseed_time_interval&quot; thresholds ensure sufficient prediction resistance over time and you can reduce those values if you think they are too high. Explicitly requesting prediction resistance is intended for more special use-cases like generating long-term secrets.</p>
<p>An <b>EVP_RAND_CTX</b> needs to have locking enabled if it acts as the parent of more than one child and the children can be accessed concurrently. This must be done by explicitly calling <b>EVP_RAND_enable_locking()</b>.</p>
<p>The RAND life-cycle is described in <b>life_cycle-rand</b>(7). In the future, the transitions described there will be enforced. When this is done, it will not be considered a breaking change to the API.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_RAND_fetch()</b> returns a pointer to a newly fetched <b>EVP_RAND</b>, or NULL if allocation failed.</p>
<p><b>EVP_RAND_get0_provider()</b> returns a pointer to the provider for the RAND, or NULL on error.</p>
<p><b>EVP_RAND_CTX_get0_rand()</b> returns a pointer to the <b>EVP_RAND</b> associated with the context.</p>
<p><b>EVP_RAND_get0_name()</b> returns the name of the random number generation algorithm.</p>
<p><b>EVP_RAND_up_ref()</b> returns 1 on success, 0 on error.</p>
<p><b>EVP_RAND_names_do_all()</b> returns 1 if the callback was called for all names. A return value of 0 means that the callback was not called for any names.</p>
<p><b>EVP_RAND_CTX_new()</b> returns either the newly allocated <b>EVP_RAND_CTX</b> structure or NULL if an error occurred.</p>
<p><b>EVP_RAND_CTX_free()</b> does not return a value.</p>
<p><b>EVP_RAND_CTX_up_ref()</b> returns 1 on success, 0 on error.</p>
<p><b>EVP_RAND_nonce()</b> returns 1 on success, 0 on error.</p>
<p><b>EVP_RAND_get_strength()</b> returns the strength of the random number generator in bits.</p>
<p><b>EVP_RAND_gettable_params()</b>, <b>EVP_RAND_gettable_ctx_params()</b> and <b>EVP_RAND_settable_ctx_params()</b> return an array of OSSL_PARAMs.</p>
<p><b>EVP_RAND_verify_zeroization()</b> returns 1 if the internal DRBG state is currently zeroed, and 0 if not.</p>
<p>The remaining functions return 1 for success and 0 or a negative value for failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>EVP_RAND-CTR-DRBG</b>(7), <b>EVP_RAND-HASH-DRBG</b>(7), <b>EVP_RAND-HMAC-DRBG</b>(7), <b>EVP_RAND-TEST-RAND</b>(7), <b>provider-rand</b>(7), <b>life_cycle-rand</b>(7)</p> <h2>HISTORY</h2>
<p><b>EVP_RAND_CTX_up_ref()</b> was added in OpenSSL 3.1.</p>
<p>The remaining functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
