---
title: "DH_meth_get_generate_params(3)"
name: "dh_meth_get_generate_params"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_meth_get_generate_params/"
description: "DH_meth_new, DH_meth_free, DH_meth_dup, DH_meth_get0_name, DH_meth_set1_name, DH_meth_get_flags, DH_meth_set_flags, DH_meth_get0_app_data, DH_meth_set0_app_data, DH_meth_get_generate_key, DH_meth_set_generate_key, DH_meth_get_compute_key, DH_meth_set_compute_key, DH_meth_get_bn_mod_exp, DH_meth_set_bn_mod_exp, DH_meth_get_init, DH_meth_set_init, DH_meth_get_finish, DH_meth_set_finish, DH_meth_get_generate_params, DH_meth_set_generate_params – Routines to build up DH methods"
---

<p>DH_meth_new, DH_meth_free, DH_meth_dup, DH_meth_get0_name, DH_meth_set1_name, DH_meth_get_flags, DH_meth_set_flags, DH_meth_get0_app_data, DH_meth_set0_app_data, DH_meth_get_generate_key, DH_meth_set_generate_key, DH_meth_get_compute_key, DH_meth_set_compute_key, DH_meth_get_bn_mod_exp, DH_meth_set_bn_mod_exp, DH_meth_get_init, DH_meth_set_init, DH_meth_get_finish, DH_meth_set_finish, DH_meth_get_generate_params, DH_meth_set_generate_params - Routines to build up DH methods</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DH_METHOD *DH_meth_new(const char *name, int flags);
 void DH_meth_free(DH_METHOD *dhm);
 DH_METHOD *DH_meth_dup(const DH_METHOD *dhm);
 const char *DH_meth_get0_name(const DH_METHOD *dhm);
 int DH_meth_set1_name(DH_METHOD *dhm, const char *name);
 int DH_meth_get_flags(const DH_METHOD *dhm);
 int DH_meth_set_flags(DH_METHOD *dhm, int flags);
 void *DH_meth_get0_app_data(const DH_METHOD *dhm);
 int DH_meth_set0_app_data(DH_METHOD *dhm, void *app_data);
 int (*DH_meth_get_generate_key(const DH_METHOD *dhm))(DH *);
 int DH_meth_set_generate_key(DH_METHOD *dhm, int (*generate_key)(DH *));
 int (*DH_meth_get_compute_key(const DH_METHOD *dhm))
     (unsigned char *key, const BIGNUM *pub_key, DH *dh);
 int DH_meth_set_compute_key(DH_METHOD *dhm,
     int (*compute_key)(unsigned char *key, const BIGNUM *pub_key, DH *dh));
 int (*DH_meth_get_bn_mod_exp(const DH_METHOD *dhm))
     (const DH *dh, BIGNUM *r, const BIGNUM *a, const BIGNUM *p,
      const BIGNUM *m, BN_CTX *ctx, BN_MONT_CTX *m_ctx);
 int DH_meth_set_bn_mod_exp(DH_METHOD *dhm,
     int (*bn_mod_exp)(const DH *dh, BIGNUM *r, const BIGNUM *a,
                       const BIGNUM *p, const BIGNUM *m, BN_CTX *ctx,
                       BN_MONT_CTX *m_ctx));
 int (*DH_meth_get_init(const DH_METHOD *dhm))(DH *);
 int DH_meth_set_init(DH_METHOD *dhm, int (*init)(DH *));
 int (*DH_meth_get_finish(const DH_METHOD *dhm))(DH *);
 int DH_meth_set_finish(DH_METHOD *dhm, int (*finish)(DH *));
 int (*DH_meth_get_generate_params(const DH_METHOD *dhm))
     (DH *, int, int, BN_GENCB *);
 int DH_meth_set_generate_params(DH_METHOD *dhm,
     int (*generate_params)(DH *, int, int, BN_GENCB *));</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use the provider APIs.</p>
<p>The <b>DH_METHOD</b> type is a structure used for the provision of custom DH implementations. It provides a set of functions used by OpenSSL for the implementation of the various DH capabilities.</p>
<p><b>DH_meth_new()</b> creates a new <b>DH_METHOD</b> structure. It should be given a unique <b>name</b> and a set of <b>flags</b>. The <b>name</b> should be a NULL terminated string, which will be duplicated and stored in the <b>DH_METHOD</b> object. It is the callers responsibility to free the original string. The flags will be used during the construction of a new <b>DH</b> object based on this <b>DH_METHOD</b>. Any new <b>DH</b> object will have those flags set by default.</p>
<p><b>DH_meth_dup()</b> creates a duplicate copy of the <b>DH_METHOD</b> object passed as a parameter. This might be useful for creating a new <b>DH_METHOD</b> based on an existing one, but with some differences.</p>
<p><b>DH_meth_free()</b> destroys a <b>DH_METHOD</b> structure and frees up any memory associated with it. If the argument is NULL, nothing is done.</p>
<p><b>DH_meth_get0_name()</b> will return a pointer to the name of this DH_METHOD. This is a pointer to the internal name string and so should not be freed by the caller. <b>DH_meth_set1_name()</b> sets the name of the DH_METHOD to <b>name</b>. The string is duplicated and the copy is stored in the DH_METHOD structure, so the caller remains responsible for freeing the memory associated with the name.</p>
<p><b>DH_meth_get_flags()</b> returns the current value of the flags associated with this DH_METHOD. <b>DH_meth_set_flags()</b> provides the ability to set these flags.</p>
<p>The functions <b>DH_meth_get0_app_data()</b> and <b>DH_meth_set0_app_data()</b> provide the ability to associate implementation specific data with the DH_METHOD. It is the application's responsibility to free this data before the DH_METHOD is freed via a call to <b>DH_meth_free()</b>.</p>
<p><b>DH_meth_get_generate_key()</b> and <b>DH_meth_set_generate_key()</b> get and set the function used for generating a new DH key pair respectively. This function will be called in response to the application calling <b>DH_generate_key()</b>. The parameter for the function has the same meaning as for <b>DH_generate_key()</b>.</p>
<p><b>DH_meth_get_compute_key()</b> and <b>DH_meth_set_compute_key()</b> get and set the function used for computing a new DH shared secret respectively. This function will be called in response to the application calling <b>DH_compute_key()</b>. The parameters for the function have the same meaning as for <b>DH_compute_key()</b>.</p>
<p><b>DH_meth_get_bn_mod_exp()</b> and <b>DH_meth_set_bn_mod_exp()</b> get and set the function used for computing the following value:</p>

<pre> r = a ^ p mod m
</pre>
<p>This function will be called by the default OpenSSL function for <b>DH_generate_key()</b>. The result is stored in the <b>r</b> parameter. This function may be NULL unless using the default generate key function, in which case it must be present.</p>
<p><b>DH_meth_get_init()</b> and <b>DH_meth_set_init()</b> get and set the function used for creating a new DH instance respectively. This function will be called in response to the application calling <b>DH_new()</b> (if the current default DH_METHOD is this one) or <b>DH_new_method()</b>. The <b>DH_new()</b> and <b>DH_new_method()</b> functions will allocate the memory for the new DH object, and a pointer to this newly allocated structure will be passed as a parameter to the function. This function may be NULL.</p>
<p><b>DH_meth_get_finish()</b> and <b>DH_meth_set_finish()</b> get and set the function used for destroying an instance of a DH object respectively. This function will be called in response to the application calling <b>DH_free()</b>. A pointer to the DH to be destroyed is passed as a parameter. The destroy function should be used for DH implementation specific clean up. The memory for the DH itself should not be freed by this function. This function may be NULL.</p>
<p><b>DH_meth_get_generate_params()</b> and <b>DH_meth_set_generate_params()</b> get and set the function used for generating DH parameters respectively. This function will be called in response to the application calling <b>DH_generate_parameters_ex()</b> (or <b>DH_generate_parameters()</b>). The parameters for the function have the same meaning as for <b>DH_generate_parameters_ex()</b>. This function may be NULL.</p> <h2>RETURN VALUES</h2>
<p><b>DH_meth_new()</b> and <b>DH_meth_dup()</b> return the newly allocated DH_METHOD object or NULL on failure.</p>
<p><b>DH_meth_get0_name()</b> and <b>DH_meth_get_flags()</b> return the name and flags associated with the DH_METHOD respectively.</p>
<p>All other DH_meth_get_*() functions return the appropriate function pointer that has been set in the DH_METHOD, or NULL if no such pointer has yet been set.</p>
<p><b>DH_meth_set1_name()</b> and all DH_meth_set_*() functions return 1 on success or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b>DH_generate_parameters</b>(3), <b><a href="/docs/linux/man/3-dh_generate_key/">DH_generate_key</a></b>(3), <b><a href="/docs/linux/man/3-dh_set_method/">DH_set_method</a></b>(3), <b><a href="/docs/linux/man/3-dh_size/">DH_size</a></b>(3), <b>DH_get0_pqg</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p>The functions described here were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
