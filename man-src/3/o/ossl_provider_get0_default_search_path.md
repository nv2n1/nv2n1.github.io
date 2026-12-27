---
title: "OSSL_PROVIDER_get0_default_search_path(3)"
name: "ossl_provider_get0_default_search_path"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_provider_get0_default_search_path/"
description: "OSSL_PROVIDER_set_default_search_path, OSSL_PROVIDER_get0_default_search_path, OSSL_PROVIDER, OSSL_PROVIDER_load, OSSL_PROVIDER_try_load, OSSL_PROVIDER_unload, OSSL_PROVIDER_load_ex, OSSL_PROVIDER_try_load_ex, OSSL_PROVIDER_available, OSSL_PROVIDER_do_all, OSSL_PROVIDER_gettable_params, OSSL_PROVIDER_get_params, OSSL_PROVIDER_query_operation, OSSL_PROVIDER_unquery_operation, OSSL_PROVIDER_get0_provider_ctx, OSSL_PROVIDER_get0_dispatch, OSSL_PROVIDER_add_builtin, OSSL_PROVIDER_get0_name, OSSL_PROVIDER_get_capabilities, OSSL_PROVIDER_add_conf_parameter, OSSL_PROVIDER_get_conf_parameters, OSSL_PROVIDER_conf_get_bool, OSSL_PROVIDER_self_test – provider routines"
---

<p>OSSL_PROVIDER_set_default_search_path, OSSL_PROVIDER_get0_default_search_path, OSSL_PROVIDER, OSSL_PROVIDER_load, OSSL_PROVIDER_try_load, OSSL_PROVIDER_unload, OSSL_PROVIDER_load_ex, OSSL_PROVIDER_try_load_ex, OSSL_PROVIDER_available, OSSL_PROVIDER_do_all, OSSL_PROVIDER_gettable_params, OSSL_PROVIDER_get_params, OSSL_PROVIDER_query_operation, OSSL_PROVIDER_unquery_operation, OSSL_PROVIDER_get0_provider_ctx, OSSL_PROVIDER_get0_dispatch, OSSL_PROVIDER_add_builtin, OSSL_PROVIDER_get0_name, OSSL_PROVIDER_get_capabilities, OSSL_PROVIDER_add_conf_parameter, OSSL_PROVIDER_get_conf_parameters, OSSL_PROVIDER_conf_get_bool, OSSL_PROVIDER_self_test - provider routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/provider.h&gt;
 typedef struct ossl_provider_st OSSL_PROVIDER;
 int OSSL_PROVIDER_set_default_search_path(OSSL_LIB_CTX *libctx,
                                           const char *path);
 const char *OSSL_PROVIDER_get0_default_search_path(OSSL_LIB_CTX *libctx);
 OSSL_PROVIDER *OSSL_PROVIDER_load(OSSL_LIB_CTX *libctx, const char *name);
 OSSL_PROVIDER *OSSL_PROVIDER_load_ex(OSSL_LIB_CTX *, const char *name,
                                      OSSL_PARAM *params);
 OSSL_PROVIDER *OSSL_PROVIDER_try_load(OSSL_LIB_CTX *libctx, const char *name,
                                       int retain_fallbacks);
 OSSL_PROVIDER *OSSL_PROVIDER_try_load_ex(OSSL_LIB_CTX *, const char *name,
                                          OSSL_PARAM *params,
                                          int retain_fallbacks);
 int OSSL_PROVIDER_unload(OSSL_PROVIDER *prov);
 int OSSL_PROVIDER_available(OSSL_LIB_CTX *libctx, const char *name);
 int OSSL_PROVIDER_do_all(OSSL_LIB_CTX *ctx,
                          int (*cb)(OSSL_PROVIDER *provider, void *cbdata),
                          void *cbdata);
 const OSSL_PARAM *OSSL_PROVIDER_gettable_params(OSSL_PROVIDER *prov);
 int OSSL_PROVIDER_get_params(OSSL_PROVIDER *prov, OSSL_PARAM params[]);
 const OSSL_ALGORITHM *OSSL_PROVIDER_query_operation(const OSSL_PROVIDER *prov,
                                                     int operation_id,
                                                     int *no_cache);
 void OSSL_PROVIDER_unquery_operation(const OSSL_PROVIDER *prov,
                                      int operation_id,
                                      const OSSL_ALGORITHM *algs);
 void *OSSL_PROVIDER_get0_provider_ctx(const OSSL_PROVIDER *prov);
 const OSSL_DISPATCH *OSSL_PROVIDER_get0_dispatch(const OSSL_PROVIDER *prov);
 int OSSL_PROVIDER_add_builtin(OSSL_LIB_CTX *libctx, const char *name,
                               ossl_provider_init_fn *init_fn);
 const char *OSSL_PROVIDER_get0_name(const OSSL_PROVIDER *prov);
 int OSSL_PROVIDER_get_capabilities(const OSSL_PROVIDER *prov,
                                    const char *capability,
                                    OSSL_CALLBACK *cb,
                                    void *arg);
 int OSSL_PROVIDER_add_conf_parameter(OSSL_PROVIDER *prov, const char *name,
                                      const char *value);
 int OSSL_PROVIDER_get_conf_parameters(OSSL_PROVIDER *prov,
                                       OSSL_PARAM params[]);
 int OSSL_PROVIDER_conf_get_bool(const OSSL_PROVIDER *prov,
                                 const char *name, int defval);
 int OSSL_PROVIDER_self_test(const OSSL_PROVIDER *prov);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_PROVIDER</b> is a type that holds internal information about implementation providers (see <b>provider</b>(7) for information on what a provider is). A provider can be built in to the application or the OpenSSL libraries, or can be a loadable module. The functions described here handle both forms.</p>
<p>Some of these functions operate within a library context, please see <b>OSSL_LIB_CTX</b>(3) for further details.</p> <h3>Functions</h3>
<p><b>OSSL_PROVIDER_set_default_search_path()</b> specifies the default search <i>path</i> that is to be used for looking for providers in the specified <i>libctx</i>. If left unspecified, an environment variable and a fall back default value will be used instead.</p>
<p><b>OSSL_PROVIDER_get0_default_search_path()</b> retrieves the default search <i>path</i> that is to be used for looking for providers in the specified <i>libctx</i>. If successful returns the path or empty string; the path is valid until the context is released or <b>OSSL_PROVIDER_set_default_search_path()</b> is called.</p>
<p><b>OSSL_PROVIDER_add_builtin()</b> is used to add a built in provider to <b>OSSL_PROVIDER</b> store in the given library context, by associating a provider name with a provider initialization function. This name can then be used with <b>OSSL_PROVIDER_load()</b>.</p>
<p><b>OSSL_PROVIDER_load()</b> loads and initializes a provider. This may simply initialize a provider that was previously added with <b>OSSL_PROVIDER_add_builtin()</b> and run its given initialization function, or load a provider module with the given name and run its provider entry point, &quot;OSSL_provider_init&quot;. The <i>name</i> can be a path to a provider module, in that case the provider name as returned by <b>OSSL_PROVIDER_get0_name()</b> will be the path. Interpretation of relative paths is platform dependent and they are relative to the configured &quot;MODULESDIR&quot; directory or the path set in the environment variable OPENSSL_MODULES if set.</p>
<p><b>OSSL_PROVIDER_try_load()</b> functions like <b>OSSL_PROVIDER_load()</b>, except that it does not disable the fallback providers if the provider cannot be loaded and initialized or if <i>retain_fallbacks</i> is nonzero. If the provider loads successfully and <i>retain_fallbacks</i> is zero, the fallback providers are disabled.</p>
<p><b>OSSL_PROVIDER_load_ex()</b> and <b>OSSL_PROVIDER_try_load_ex()</b> are the variants of the previous functions accepting an &quot;OSSL_PARAM&quot; array of the parameters that are passed as the configuration of the loaded provider. The parameters of any type but &quot;OSSL_PARAM_UTF8_STRING&quot; are silently ignored. If the parameters are provided, they replace <b>all</b> the ones specified in the configuration file.</p>
<p><b>OSSL_PROVIDER_unload()</b> unloads the given provider. For a provider added with <b>OSSL_PROVIDER_add_builtin()</b>, this simply runs its teardown function. It is not necessary to explicitly unload providers before calling <b>OSSL_LIB_CTX_free</b>(3), as freeing a library context automatically deactivates and frees all providers associated with it. <b>OSSL_PROVIDER_unload()</b> must not be called after <b>OSSL_LIB_CTX_free</b>(3) has been called on the associated library context.</p>
<p><b>OSSL_PROVIDER_available()</b> checks if a named provider is available for use.</p>
<p><b>OSSL_PROVIDER_do_all()</b> iterates over all loaded providers, calling <i>cb</i> for each one, with the current provider in <i>provider</i> and the <i>cbdata</i> that comes from the caller. If no other provider has been loaded before calling this function, the default provider is still available as fallback. See <b>OSSL_PROVIDER-default</b>(7) for more information on this fallback behaviour.</p>
<p><b>OSSL_PROVIDER_gettable_params()</b> is used to get a provider parameter descriptor set as a constant <b>OSSL_PARAM</b>(3) array.</p>
<p><b>OSSL_PROVIDER_get_params()</b> is used to get provider parameter values. The caller must prepare the <b>OSSL_PARAM</b>(3) array before calling this function, and the variables acting as buffers for this parameter array should be filled with data when it returns successfully.</p>
<p><b>OSSL_PROVIDER_add_conf_parameter()</b> sets the provider configuration parameter <i>name</i> to <i>value</i>. Provider configuration parameters are managed by the OpenSSL core and normally set in the configuration file, but can also be set early in the main program before a provider is in use by multiple threads. Parameters that only affect provider initialisation must, for now, be set in the configuration file, only parameters that are also queried later have any affect when set via this interface. Only text parameters can be given, and it's up to the provider to interpret them.</p>
<p><b>OSSL_PROVIDER_get_conf_parameters()</b> retrieves global configuration parameters associated with <i>prov</i>. These configuration parameters are stored for each provider by the OpenSSL core, not the provider itself, parameters managed by the provider are queried via <b>OSSL_PROVIDER_get_params()</b> described above. The parameters are returned by reference, not as copies, and so the elements of the <i>param</i> array must have <b>OSSL_PARAM_UTF8_PTR</b> as their <b>data_type</b>.</p>
<p><b>OSSL_PROVIDER_conf_get_bool()</b> parses the global configuration parameter <i>name</i> associated with provider <i>prov</i> as a boolean value, returning a default value <i>defval</i> when unable to retrieve or parse the parameter. Parameter values equal (case-insensitively) to 1, &quot;on&quot;, &quot;yes&quot;, or &quot;true&quot; yield a true (nonzero) result. Parameter values equal (case-insensitively) to 0, &quot;off&quot;, &quot;no&quot;, or &quot;false&quot; yield a false (zero) result.</p>
<p><b>OSSL_PROVIDER_self_test()</b> is used to run a provider's self tests on demand. If the self tests fail then the provider will fail to provide any further services and algorithms. <b>OSSL_SELF_TEST_set_callback</b>(3) may be called beforehand in order to display diagnostics for the running self tests.</p>
<p><b>OSSL_PROVIDER_query_operation()</b> calls the provider's <i>query_operation</i> function (see <b>provider</b>(7)), if the provider has one. It returns an array of <i>OSSL_ALGORITHM</i> for the given <i>operation_id</i> terminated by an all NULL OSSL_ALGORITHM entry. This is considered a low-level function that most applications should not need to call.</p>
<p><b>OSSL_PROVIDER_unquery_operation()</b> calls the provider's <i>unquery_operation</i> function (see <b>provider</b>(7)), if the provider has one. This is considered a low-level function that most applications should not need to call.</p>
<p><b>OSSL_PROVIDER_get0_provider_ctx()</b> returns the provider context for the given provider. The provider context is an opaque handle set by the provider itself and is passed back to the provider by libcrypto in various function calls.</p>
<p><b>OSSL_PROVIDER_get0_dispatch()</b> returns the provider's dispatch table as it was returned in the <i>out</i> parameter from the provider's init function. See <b>provider-base</b>(7).</p>
<p>If it is permissible to cache references to this array then <i>*no_store</i> is set to 0 or 1 otherwise. If the array is not cacheable then it is assumed to have a short lifetime.</p>
<p><b>OSSL_PROVIDER_get0_name()</b> returns the name of the given provider.</p>
<p><b>OSSL_PROVIDER_get_capabilities()</b> provides information about the capabilities supported by the provider specified in <i>prov</i> with the capability name <i>capability</i>. For each capability of that name supported by the provider it will call the callback <i>cb</i> and supply a set of <b>OSSL_PARAM</b>(3)s describing the capability. It will also pass back the argument <i>arg</i>. For more details about capabilities and what they can be used for please see &quot;CAPABILITIES&quot; in <b>provider-base</b>(7).</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_PROVIDER_set_default_search_path()</b>, <b>OSSL_PROVIDER_add()</b>, <b>OSSL_PROVIDER_unload()</b>, <b>OSSL_PROVIDER_get_params()</b>, <b>OSSL_PROVIDER_add_conf_parameter()</b>, <b>OSSL_PROVIDER_get_conf_parameters()</b> and <b>OSSL_PROVIDER_get_capabilities()</b> return 1 on success, or 0 on error.</p>
<p><b>OSSL_PROVIDER_get0_default_search_path()</b> returns a pointer to a path on success, or NULL on error or if the path has not previously been set.</p>
<p><b>OSSL_PROVIDER_load()</b> and <b>OSSL_PROVIDER_try_load()</b> return a pointer to a provider object on success, or NULL on error.</p>
<p><b>OSSL_PROVIDER_do_all()</b> returns 1 if the callback <i>cb</i> returns 1 for every provider it is called with, or 0 if any provider callback invocation returns 0; callback processing stops at the first callback invocation on a provider that returns 0.</p>
<p><b>OSSL_PROVIDER_available()</b> returns 1 if the named provider is available, otherwise 0.</p>
<p><b>OSSL_PROVIDER_gettable_params()</b> returns a pointer to an array of constant <b>OSSL_PARAM</b>(3), or NULL if none is provided.</p>
<p><b>OSSL_PROVIDER_get_params()</b> and returns 1 on success, or 0 on error.</p>
<p><b>OSSL_PROVIDER_query_operation()</b> returns an array of OSSL_ALGORITHM or NULL on error.</p>
<p><b>OSSL_PROVIDER_self_test()</b> returns 1 if the self tests pass, or 0 on error.</p> <h2>EXAMPLES</h2>
<p>This demonstrates how to load the provider module &quot;foo&quot; and ask for its build information.</p>

<pre> #include &lt;openssl/params.h&gt;
 #include &lt;openssl/provider.h&gt;
 #include &lt;openssl/err.h&gt;
 OSSL_PROVIDER *prov = NULL;
 const char *build = NULL;
 OSSL_PARAM request[] = {
     { &quot;buildinfo&quot;, OSSL_PARAM_UTF8_PTR, &amp;build, 0, 0 },
     { NULL, 0, NULL, 0, 0 }
 };
 if ((prov = OSSL_PROVIDER_load(NULL, &quot;foo&quot;)) != NULL
     &amp;&amp; OSSL_PROVIDER_get_params(prov, request))
     printf(&quot;Provider 'foo' buildinfo: %s\n&quot;, build);
 else
     ERR_print_errors_fp(stderr);
</pre> <h2>SEE ALSO</h2>
<p><b>openssl-core.h</b>(7), <b>OSSL_LIB_CTX</b>(3), <b>provider</b>(7)</p> <h2>HISTORY</h2>
<p>The type and functions described here were added in OpenSSL 3.0.</p>
<p>The <i>OSSL_PROVIDER_load_ex</i> and <i>OSSL_PROVIDER_try_load_ex</i> functions were added in OpenSSL 3.2.</p>
<p>The <i>OSSL_PROVIDER_add_conf_parameter</i>, <i>OSSL_PROVIDER_get_conf_parameters</i>, and <i>OSSL_PROVIDER_conf_get_bool</i> functions were added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
