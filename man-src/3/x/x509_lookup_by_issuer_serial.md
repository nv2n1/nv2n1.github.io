---
title: "X509_LOOKUP_by_issuer_serial(3)"
name: "x509_lookup_by_issuer_serial"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_lookup_by_issuer_serial/"
description: "X509_LOOKUP, X509_LOOKUP_TYPE, X509_LOOKUP_new, X509_LOOKUP_free, X509_LOOKUP_init, X509_LOOKUP_shutdown, X509_LOOKUP_set_method_data, X509_LOOKUP_get_method_data, X509_LOOKUP_ctrl_ex, X509_LOOKUP_ctrl, X509_LOOKUP_load_file_ex, X509_LOOKUP_load_file, X509_LOOKUP_add_dir, X509_LOOKUP_add_store_ex, X509_LOOKUP_add_store, X509_LOOKUP_load_store_ex, X509_LOOKUP_load_store, X509_LOOKUP_get_store, X509_LOOKUP_by_subject_ex, X509_LOOKUP_by_subject, X509_LOOKUP_by_issuer_serial, X509_LOOKUP_by_fingerprint, X509_LOOKUP_by_alias – OpenSSL certificate lookup mechanisms"
---

<p>X509_LOOKUP, X509_LOOKUP_TYPE, X509_LOOKUP_new, X509_LOOKUP_free, X509_LOOKUP_init, X509_LOOKUP_shutdown, X509_LOOKUP_set_method_data, X509_LOOKUP_get_method_data, X509_LOOKUP_ctrl_ex, X509_LOOKUP_ctrl, X509_LOOKUP_load_file_ex, X509_LOOKUP_load_file, X509_LOOKUP_add_dir, X509_LOOKUP_add_store_ex, X509_LOOKUP_add_store, X509_LOOKUP_load_store_ex, X509_LOOKUP_load_store, X509_LOOKUP_get_store, X509_LOOKUP_by_subject_ex, X509_LOOKUP_by_subject, X509_LOOKUP_by_issuer_serial, X509_LOOKUP_by_fingerprint, X509_LOOKUP_by_alias - OpenSSL certificate lookup mechanisms</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 typedef x509_lookup_st X509_LOOKUP;
 typedef enum X509_LOOKUP_TYPE;
 X509_LOOKUP *X509_LOOKUP_new(X509_LOOKUP_METHOD *method);
 int X509_LOOKUP_init(X509_LOOKUP *ctx);
 int X509_LOOKUP_shutdown(X509_LOOKUP *ctx);
 void X509_LOOKUP_free(X509_LOOKUP *ctx);
 int X509_LOOKUP_set_method_data(X509_LOOKUP *ctx, void *data);
 void *X509_LOOKUP_get_method_data(const X509_LOOKUP *ctx);
 int X509_LOOKUP_ctrl_ex(X509_LOOKUP *ctx, int cmd, const char *argc, long argl,
                         char **ret, OSSL_LIB_CTX *libctx, const char *propq);
 int X509_LOOKUP_ctrl(X509_LOOKUP *ctx, int cmd, const char *argc,
                      long argl, char **ret);
 int X509_LOOKUP_load_file_ex(X509_LOOKUP *ctx, char *name, long type,
                              OSSL_LIB_CTX *libctx, const char *propq);
 int X509_LOOKUP_load_file(X509_LOOKUP *ctx, char *name, long type);
 int X509_LOOKUP_load_file_ex(X509_LOOKUP *ctx, char *name, long type,
                              OSSL_LIB_CTX *libctx, const char *propq);
 int X509_LOOKUP_add_dir(X509_LOOKUP *ctx, char *name, long type);
 int X509_LOOKUP_add_store_ex(X509_LOOKUP *ctx, char *uri, OSSL_LIB_CTX *libctx,
                              const char *propq);
 int X509_LOOKUP_add_store(X509_LOOKUP *ctx, char *uri);
 int X509_LOOKUP_load_store_ex(X509_LOOKUP *ctx, char *uri, OSSL_LIB_CTX *libctx,
                               const char *propq);
 int X509_LOOKUP_load_store(X509_LOOKUP *ctx, char *uri);
 X509_STORE *X509_LOOKUP_get_store(const X509_LOOKUP *ctx);
 int X509_LOOKUP_by_subject_ex(X509_LOOKUP *ctx, X509_LOOKUP_TYPE type,
                               const X509_NAME *name, X509_OBJECT *ret,
                               OSSL_LIB_CTX *libctx, const char *propq);
 int X509_LOOKUP_by_subject(X509_LOOKUP *ctx, X509_LOOKUP_TYPE type,
                            const X509_NAME *name, X509_OBJECT *ret);
 int X509_LOOKUP_by_issuer_serial(X509_LOOKUP *ctx, X509_LOOKUP_TYPE type,
                                  const X509_NAME *name,
                                  const ASN1_INTEGER *serial, X509_OBJECT *ret);
 int X509_LOOKUP_by_fingerprint(X509_LOOKUP *ctx, X509_LOOKUP_TYPE type,
                                const unsigned char *bytes, int len,
                                X509_OBJECT *ret);
 int X509_LOOKUP_by_alias(X509_LOOKUP *ctx, X509_LOOKUP_TYPE type,
                          const char *str, int len, X509_OBJECT *ret);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>X509_LOOKUP</b> structure holds the information needed to look up certificates and CRLs according to an associated <b>X509_LOOKUP_METHOD</b>(3). Multiple <b>X509_LOOKUP</b> instances can be added to an <b>X509_STORE</b>(3) to enable lookup in that store.</p>
<p><b>X509_LOOKUP_new()</b> creates a new <b>X509_LOOKUP</b> using the given lookup <i>method</i>. It can also be created by calling <b>X509_STORE_add_lookup</b>(3), which will associate a <b>X509_STORE</b> with the lookup mechanism.</p>
<p><b>X509_LOOKUP_init()</b> initializes the internal state and resources as needed by the given <b>X509_LOOKUP</b> to do its work.</p>
<p><b>X509_LOOKUP_shutdown()</b> tears down the internal state and resources of the given <b>X509_LOOKUP</b>.</p>
<p><b>X509_LOOKUP_free()</b> destructs the given <b>X509_LOOKUP</b>. If the argument is NULL, nothing is done.</p>
<p><b>X509_LOOKUP_set_method_data()</b> and <b>X509_LOOKUP_get_method_data()</b> associates and retrieves a pointer to application data to and from the given <b>X509_LOOKUP</b>, respectively.</p>
<p><b>X509_LOOKUP_ctrl_ex()</b> is used to set or get additional data to or from a <b>X509_LOOKUP</b> structure using any control function in the associated <b>X509_LOOKUP_METHOD</b>(3). The arguments of the control command are passed via <i>argc</i> and <i>argl</i>, its return value via <i>*ret</i>. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers. The meaning of the arguments depends on the <i>cmd</i> number of the control command. In general, this function is not called directly, but wrapped by a macro call, see below. The control <i>cmd</i>s known to OpenSSL are discussed in more depth in &quot;Control Commands&quot;.</p>
<p><b>X509_LOOKUP_ctrl()</b> is similar to <b>X509_LOOKUP_ctrl_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_LOOKUP_load_file_ex()</b> passes a filename to be loaded immediately into the associated <b>X509_STORE</b>. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers. <i>type</i> indicates what type of object is expected. This can only be used with a lookup using the implementation <b>X509_LOOKUP_file</b>(3).</p>
<p><b>X509_LOOKUP_load_file()</b> is similar to <b>X509_LOOKUP_load_file_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_LOOKUP_add_dir()</b> passes a directory specification from which certificates and CRLs are loaded on demand into the associated <b>X509_STORE</b>. <i>type</i> indicates what type of object is expected. This can only be used with a lookup using the implementation <b>X509_LOOKUP_hash_dir</b>(3).</p>
<p><b>X509_LOOKUP_add_store_ex()</b> passes a URI for a directory-like structure from which containers with certificates and CRLs are loaded on demand into the associated <b>X509_STORE</b>. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers.</p>
<p><b>X509_LOOKUP_add_store()</b> is similar to <b>X509_LOOKUP_add_store_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_LOOKUP_load_store_ex()</b> passes a URI for a single container from which certificates and CRLs are immediately loaded into the associated <b>X509_STORE</b>. The library context <i>libctx</i> and property query <i>propq</i> are used when fetching algorithms from providers. These functions can only be used with a lookup using the implementation <b>X509_LOOKUP_store</b>(3).</p>
<p><b>X509_LOOKUP_load_store()</b> is similar to <b>X509_LOOKUP_load_store_ex()</b> but uses NULL for the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>X509_LOOKUP_load_file_ex()</b>, <b>X509_LOOKUP_load_file()</b>, <b>X509_LOOKUP_add_dir()</b>, <b>X509_LOOKUP_add_store_ex()</b> <b>X509_LOOKUP_add_store()</b>, <b>X509_LOOKUP_load_store_ex()</b> and <b>X509_LOOKUP_load_store()</b> are implemented as macros that use <b>X509_LOOKUP_ctrl()</b>.</p>
<p><b>X509_LOOKUP_by_subject_ex()</b>, <b>X509_LOOKUP_by_subject()</b>, <b>X509_LOOKUP_by_issuer_serial()</b>, <b>X509_LOOKUP_by_fingerprint()</b>, and <b>X509_LOOKUP_by_alias()</b> look up certificates and CRLs in the <b>X509_STORE</b>(3) associated with the <b>X509_LOOKUP</b> using different criteria, where the looked up object is stored in <i>ret</i>. Some of the underlying <b>X509_LOOKUP_METHOD</b>s will also cache objects matching the criteria in the associated <b>X509_STORE</b>, which makes it possible to handle cases where the criteria have more than one hit.</p> <h3>Control Commands</h3>
<p>The <b>X509_LOOKUP_METHOD</b>s built into OpenSSL recognize the following <b>X509_LOOKUP_ctrl()</b> <i>cmd</i>s:</p>
<dl> 
<dt><b>X509_L_FILE_LOAD</b></dt> 
<dd>This is the command that <b>X509_LOOKUP_load_file_ex()</b> and <b>X509_LOOKUP_load_file()</b> use. The filename is passed in <i>argc</i>, and the type in <i>argl</i>.</dd> 
<dt><b>X509_L_ADD_DIR</b></dt> 
<dd>This is the command that <b>X509_LOOKUP_add_dir()</b> uses. The directory specification is passed in <i>argc</i>, and the type in <i>argl</i>.</dd> 
<dt><b>X509_L_ADD_STORE</b></dt> 
<dd>This is the command that <b>X509_LOOKUP_add_store_ex()</b> and <b>X509_LOOKUP_add_store()</b> use. The URI is passed in <i>argc</i>.</dd> 
<dt><b>X509_L_LOAD_STORE</b></dt> 
<dd>This is the command that <b>X509_LOOKUP_load_store_ex()</b> and <b>X509_LOOKUP_load_store()</b> use. The URI is passed in <i>argc</i>.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>X509_LOOKUP_new()</b> returns a <b>X509_LOOKUP</b> pointer when successful, or NULL on error.</p>
<p><b>X509_LOOKUP_init()</b> and <b>X509_LOOKUP_shutdown()</b> return 1 on success, or 0 on error.</p>
<p><b>X509_LOOKUP_ctrl_ex()</b> and <b>X509_LOOKUP_ctrl()</b> return -1 if the <b>X509_LOOKUP</b> doesn't have an associated <b>X509_LOOKUP_METHOD</b>, or 1 if the doesn't have a control function. Otherwise, it returns what the control function in the <b>X509_LOOKUP_METHOD</b> returns, which is usually 1 on success and 0 on error but could also be -1 on failure.</p>
<p><b>X509_LOOKUP_get_store()</b> returns a <b>X509_STORE</b> pointer if there is one, otherwise NULL.</p>
<p><b>X509_LOOKUP_by_subject_ex()</b> returns 0 if there is no <b>X509_LOOKUP_METHOD</b> that implements any of the <b>get_by_subject_ex()</b> or <b>get_by_subject()</b> functions. It calls <b>get_by_subject_ex()</b> if present, otherwise <b>get_by_subject()</b>, and returns the result of the function, which is usually 1 on success and 0 on error.</p>
<p><b>X509_LOOKUP_by_subject()</b> is similar to <b>X509_LOOKUP_by_subject_ex()</b> but passes NULL for both the libctx and propq.</p>
<p><b>X509_LOOKUP_by_issuer_serial()</b>, <b>X509_LOOKUP_by_fingerprint()</b>, and <b>X509_LOOKUP_by_alias()</b> all return 0 if there is no <b>X509_LOOKUP_METHOD</b> or that method doesn't implement the corresponding function. Otherwise, they return what the corresponding function in the <b>X509_LOOKUP_METHOD</b> returns, which is usually 1 on success and 0 in error.</p> <h2>SEE ALSO</h2>
<p><b>X509_LOOKUP_METHOD</b>(3), <b>X509_STORE</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>X509_LOOKUP_by_subject_ex()</b> and <b>X509_LOOKUP_ctrl_ex()</b> were added in OpenSSL 3.0.</p>
<p>The macros <b>X509_LOOKUP_load_file_ex()</b>, <b>X509_LOOKUP_load_store_ex()</b> and <b>X509_LOOKUP_add_store_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
