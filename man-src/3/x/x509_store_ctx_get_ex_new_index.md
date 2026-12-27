---
title: "X509_STORE_CTX_get_ex_new_index(3)"
name: "x509_store_ctx_get_ex_new_index"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_ctx_get_ex_new_index/"
description: "BIO_get_ex_new_index, BIO_set_ex_data, BIO_get_ex_data, BIO_set_app_data, BIO_get_app_data, DH_get_ex_new_index, DH_set_ex_data, DH_get_ex_data, DSA_get_ex_new_index, DSA_set_ex_data, DSA_get_ex_data, EC_KEY_get_ex_new_index, EC_KEY_set_ex_data, EC_KEY_get_ex_data, EVP_PKEY_get_ex_new_index, EVP_PKEY_set_ex_data, EVP_PKEY_get_ex_data, RSA_get_ex_new_index, RSA_set_ex_data, RSA_get_ex_data, RSA_set_app_data, RSA_get_app_data, SSL_get_ex_new_index, SSL_set_ex_data, SSL_get_ex_data, SSL_set_app_data, SSL_get_app_data, SSL_CTX_get_ex_new_index, SSL_CTX_set_ex_data, SSL_CTX_get_ex_data, SSL_CTX_set_app_data, SSL_CTX_get_app_data, SSL_SESSION_get_ex_new_index, SSL_SESSION_set_ex_data, SSL_SESSION_get_ex_data, SSL_SESSION_set_app_data, SSL_SESSION_get_app_data, UI_get_ex_new_index, UI_set_ex_data, UI_get_ex_data, UI_set_app_data, UI_get_app_data, X509_STORE_CTX_get_ex_new_index, X509_STORE_CTX_set_ex_data, X509_STORE_CTX_get_ex_data, X509_STORE_CTX_set_app_data, X509_STORE_CTX_get_app_data, X509_STORE_get_ex_new_index, X509_STORE_set_ex_data, X509_STORE_get_ex_data, X509_get_ex_new_index, X509_set_ex_data, X509_get_ex_data – application-specific data"
---

<p>BIO_get_ex_new_index, BIO_set_ex_data, BIO_get_ex_data, BIO_set_app_data, BIO_get_app_data, DH_get_ex_new_index, DH_set_ex_data, DH_get_ex_data, DSA_get_ex_new_index, DSA_set_ex_data, DSA_get_ex_data, EC_KEY_get_ex_new_index, EC_KEY_set_ex_data, EC_KEY_get_ex_data, EVP_PKEY_get_ex_new_index, EVP_PKEY_set_ex_data, EVP_PKEY_get_ex_data, RSA_get_ex_new_index, RSA_set_ex_data, RSA_get_ex_data, RSA_set_app_data, RSA_get_app_data, SSL_get_ex_new_index, SSL_set_ex_data, SSL_get_ex_data, SSL_set_app_data, SSL_get_app_data, SSL_CTX_get_ex_new_index, SSL_CTX_set_ex_data, SSL_CTX_get_ex_data, SSL_CTX_set_app_data, SSL_CTX_get_app_data, SSL_SESSION_get_ex_new_index, SSL_SESSION_set_ex_data, SSL_SESSION_get_ex_data, SSL_SESSION_set_app_data, SSL_SESSION_get_app_data, UI_get_ex_new_index, UI_set_ex_data, UI_get_ex_data, UI_set_app_data, UI_get_app_data, X509_STORE_CTX_get_ex_new_index, X509_STORE_CTX_set_ex_data, X509_STORE_CTX_get_ex_data, X509_STORE_CTX_set_app_data, X509_STORE_CTX_get_app_data, X509_STORE_get_ex_new_index, X509_STORE_set_ex_data, X509_STORE_get_ex_data, X509_get_ex_new_index, X509_set_ex_data, X509_get_ex_data - application-specific data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int TYPE_get_ex_new_index(long argl, void *argp,
                           CRYPTO_EX_new *new_func,
                           CRYPTO_EX_dup *dup_func,
                           CRYPTO_EX_free *free_func);
 int TYPE_set_ex_data(TYPE *d, int idx, void *arg);
 void *TYPE_get_ex_data(const TYPE *d, int idx);
 #define TYPE_set_app_data(TYPE *d, void *arg)
 #define TYPE_get_app_data(TYPE *d)</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DH_get_ex_new_index(long argl, void *argp, CRYPTO_EX_new *new_func,
                         CRYPTO_EX_dup *dup_func, CRYPTO_EX_free *free_func);
 int DH_set_ex_data(DH *type, int idx, void *arg);
 void *DH_get_ex_data(DH *type, int idx);
 int DSA_get_ex_new_index(long argl, void *argp, CRYPTO_EX_new *new_func,
                          CRYPTO_EX_dup *dup_func, CRYPTO_EX_free *free_func);
 int DSA_set_ex_data(DSA *type, int idx, void *arg);
 void *DSA_get_ex_data(DSA *type, int idx);
 int EC_KEY_get_ex_new_index(long argl, void *argp, CRYPTO_EX_new *new_func,
                             CRYPTO_EX_dup *dup_func, CRYPTO_EX_free *free_func);
 int EC_KEY_set_ex_data(EC_KEY *type, int idx, void *arg);
 void *EC_KEY_get_ex_data(EC_KEY *type, int idx);
 int RSA_get_ex_new_index(long argl, void *argp, CRYPTO_EX_new *new_func,
                          CRYPTO_EX_dup *dup_func, CRYPTO_EX_free *free_func);
 int RSA_set_ex_data(RSA *type, int idx, void *arg);
 void *RSA_get_ex_data(RSA *type, int idx);
 int RSA_set_app_data(RSA *type, void *arg);
 void *RSA_get_app_data(RSA *type);</code></pre><h2>DESCRIPTION</h2>
<p>In the description here, <i>TYPE</i> is used a placeholder for any of the OpenSSL datatypes listed in <b>CRYPTO_get_ex_new_index</b>(3).</p>
<p>All functions with a <i>TYPE</i> of <b>DH</b>, <b>DSA</b>, <b>RSA</b> and <b>EC_KEY</b> are deprecated. Applications should instead use <b>EVP_PKEY_set_ex_data()</b>, <b>EVP_PKEY_get_ex_data()</b> and <b>EVP_PKEY_get_ex_new_index()</b>.</p>
<p>These functions handle application-specific data for OpenSSL data structures.</p>
<p><b>TYPE_get_ex_new_index()</b> is a macro that calls <b>CRYPTO_get_ex_new_index()</b> with the correct <b>index</b> value.</p>
<p><b>TYPE_set_ex_data()</b> is a function that calls <b>CRYPTO_set_ex_data()</b> with an offset into the opaque exdata part of the TYPE object. <i>d</i> <b>MUST NOT</b> be NULL.</p>
<p><b>TYPE_get_ex_data()</b> is a function that calls <b>CRYPTO_get_ex_data()</b> with an offset into the opaque exdata part of the TYPE object. <i>d</i> <b>MUST NOT</b> be NULL.</p>
<p>For compatibility with previous releases, the exdata index of zero is reserved for &quot;application data.&quot; There are two convenience functions for this. <b>TYPE_set_app_data()</b> is a macro that invokes <b>TYPE_set_ex_data()</b> with <b>idx</b> set to zero. <b>TYPE_get_app_data()</b> is a macro that invokes <b>TYPE_get_ex_data()</b> with <b>idx</b> set to zero.</p> <h2>RETURN VALUES</h2>
<p><b>TYPE_get_ex_new_index()</b> returns a new index on success or -1 on error.</p>
<p><b>TYPE_set_ex_data()</b> returns 1 on success or 0 on error.</p>
<p><b>TYPE_get_ex_data()</b> returns the application data or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>CRYPTO_get_ex_new_index</b>(3).</p> <h2>HISTORY</h2>
<p>The functions <b>DH_get_ex_new_index()</b>, <b>DH_set_ex_data()</b>, <b>DH_get_ex_data()</b>, <b>DSA_get_ex_new_index()</b>, <b>DSA_set_ex_data()</b>, <b>DSA_get_ex_data()</b>, <b>EC_KEY_get_ex_new_index()</b>, <b>EC_KEY_set_ex_data()</b>, <b>EC_KEY_get_ex_data()</b>, <b>RSA_get_ex_new_index()</b>, <b>RSA_set_ex_data()</b>, <b>RSA_get_ex_data()</b>, <b>RSA_set_app_data()</b> and <b>RSA_get_app_data()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
