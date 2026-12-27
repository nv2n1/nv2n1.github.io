---
title: "X509_LOOKUP_meth_set_get_by_issuer_serial(3)"
name: "x509_lookup_meth_set_get_by_issuer_serial"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_lookup_meth_set_get_by_issuer_serial/"
description: "X509_LOOKUP_METHOD, X509_LOOKUP_meth_new, X509_LOOKUP_meth_free, X509_LOOKUP_meth_set_new_item, X509_LOOKUP_meth_get_new_item, X509_LOOKUP_meth_set_free, X509_LOOKUP_meth_get_free, X509_LOOKUP_meth_set_init, X509_LOOKUP_meth_get_init, X509_LOOKUP_meth_set_shutdown, X509_LOOKUP_meth_get_shutdown, X509_LOOKUP_ctrl_fn, X509_LOOKUP_meth_set_ctrl, X509_LOOKUP_meth_get_ctrl, X509_LOOKUP_get_by_subject_fn, X509_LOOKUP_meth_set_get_by_subject, X509_LOOKUP_meth_get_get_by_subject, X509_LOOKUP_get_by_issuer_serial_fn, X509_LOOKUP_meth_set_get_by_issuer_serial, X509_LOOKUP_meth_get_get_by_issuer_serial, X509_LOOKUP_get_by_fingerprint_fn, X509_LOOKUP_meth_set_get_by_fingerprint, X509_LOOKUP_meth_get_get_by_fingerprint, X509_LOOKUP_get_by_alias_fn, X509_LOOKUP_meth_set_get_by_alias, X509_LOOKUP_meth_get_get_by_alias, X509_OBJECT_set1_X509, X509_OBJECT_set1_X509_CRL – Routines to build up X509_LOOKUP methods"
---

<p>X509_LOOKUP_METHOD, X509_LOOKUP_meth_new, X509_LOOKUP_meth_free, X509_LOOKUP_meth_set_new_item, X509_LOOKUP_meth_get_new_item, X509_LOOKUP_meth_set_free, X509_LOOKUP_meth_get_free, X509_LOOKUP_meth_set_init, X509_LOOKUP_meth_get_init, X509_LOOKUP_meth_set_shutdown, X509_LOOKUP_meth_get_shutdown, X509_LOOKUP_ctrl_fn, X509_LOOKUP_meth_set_ctrl, X509_LOOKUP_meth_get_ctrl, X509_LOOKUP_get_by_subject_fn, X509_LOOKUP_meth_set_get_by_subject, X509_LOOKUP_meth_get_get_by_subject, X509_LOOKUP_get_by_issuer_serial_fn, X509_LOOKUP_meth_set_get_by_issuer_serial, X509_LOOKUP_meth_get_get_by_issuer_serial, X509_LOOKUP_get_by_fingerprint_fn, X509_LOOKUP_meth_set_get_by_fingerprint, X509_LOOKUP_meth_get_get_by_fingerprint, X509_LOOKUP_get_by_alias_fn, X509_LOOKUP_meth_set_get_by_alias, X509_LOOKUP_meth_get_get_by_alias, X509_OBJECT_set1_X509, X509_OBJECT_set1_X509_CRL - Routines to build up X509_LOOKUP methods</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 typedef x509_lookup_method_st X509_LOOKUP_METHOD;
 X509_LOOKUP_METHOD *X509_LOOKUP_meth_new(const char *name);
 void X509_LOOKUP_meth_free(X509_LOOKUP_METHOD *method);
 int X509_LOOKUP_meth_set_new_item(X509_LOOKUP_METHOD *method,
                                   int (*new_item) (X509_LOOKUP *ctx));
 int (*X509_LOOKUP_meth_get_new_item(const X509_LOOKUP_METHOD* method))
     (X509_LOOKUP *ctx);
 int X509_LOOKUP_meth_set_free(X509_LOOKUP_METHOD *method,
                               void (*free) (X509_LOOKUP *ctx));
 void (*X509_LOOKUP_meth_get_free(const X509_LOOKUP_METHOD* method))
     (X509_LOOKUP *ctx);
 int X509_LOOKUP_meth_set_init(X509_LOOKUP_METHOD *method,
                               int (*init) (X509_LOOKUP *ctx));
 int (*X509_LOOKUP_meth_get_init(const X509_LOOKUP_METHOD* method))
     (X509_LOOKUP *ctx);
 int X509_LOOKUP_meth_set_shutdown(X509_LOOKUP_METHOD *method,
                                   int (*shutdown) (X509_LOOKUP *ctx));
 int (*X509_LOOKUP_meth_get_shutdown(const X509_LOOKUP_METHOD* method))
     (X509_LOOKUP *ctx);
 typedef int (*X509_LOOKUP_ctrl_fn)(X509_LOOKUP *ctx, int cmd, const char *argc,
                                    long argl, char **ret);
 int X509_LOOKUP_meth_set_ctrl(X509_LOOKUP_METHOD *method,
     X509_LOOKUP_ctrl_fn ctrl_fn);
 X509_LOOKUP_ctrl_fn X509_LOOKUP_meth_get_ctrl(const X509_LOOKUP_METHOD *method);
 typedef int (*X509_LOOKUP_get_by_subject_fn)(X509_LOOKUP *ctx,
                                              X509_LOOKUP_TYPE type,
                                              const X509_NAME *name,
                                              X509_OBJECT *ret);
 int X509_LOOKUP_meth_set_get_by_subject(X509_LOOKUP_METHOD *method,
     X509_LOOKUP_get_by_subject_fn fn);
 X509_LOOKUP_get_by_subject_fn X509_LOOKUP_meth_get_get_by_subject(
     const X509_LOOKUP_METHOD *method);
 typedef int (*X509_LOOKUP_get_by_issuer_serial_fn)(X509_LOOKUP *ctx,
                                                    X509_LOOKUP_TYPE type,
                                                    const X509_NAME *name,
                                                    const ASN1_INTEGER *serial,
                                                    X509_OBJECT *ret);
 int X509_LOOKUP_meth_set_get_by_issuer_serial(
     X509_LOOKUP_METHOD *method, X509_LOOKUP_get_by_issuer_serial_fn fn);
 X509_LOOKUP_get_by_issuer_serial_fn X509_LOOKUP_meth_get_get_by_issuer_serial(
     const X509_LOOKUP_METHOD *method);
 typedef int (*X509_LOOKUP_get_by_fingerprint_fn)(X509_LOOKUP *ctx,
                                                  X509_LOOKUP_TYPE type,
                                                  const unsigned char* bytes,
                                                  int len,
                                                  X509_OBJECT *ret);
 int X509_LOOKUP_meth_set_get_by_fingerprint(X509_LOOKUP_METHOD *method,
     X509_LOOKUP_get_by_fingerprint_fn fn);
 X509_LOOKUP_get_by_fingerprint_fn X509_LOOKUP_meth_get_get_by_fingerprint(
     const X509_LOOKUP_METHOD *method);
 typedef int (*X509_LOOKUP_get_by_alias_fn)(X509_LOOKUP *ctx,
                                            X509_LOOKUP_TYPE type,
                                            const char *str,
                                            int len,
                                            X509_OBJECT *ret);
 int X509_LOOKUP_meth_set_get_by_alias(X509_LOOKUP_METHOD *method,
     X509_LOOKUP_get_by_alias_fn fn);
 X509_LOOKUP_get_by_alias_fn X509_LOOKUP_meth_get_get_by_alias(
     const X509_LOOKUP_METHOD *method);
 int X509_OBJECT_set1_X509(X509_OBJECT *a, X509 *obj);
 int X509_OBJECT_set1_X509_CRL(X509_OBJECT *a, X509_CRL *obj);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>X509_LOOKUP_METHOD</b> type is a structure used for the implementation of new X509_LOOKUP types. It provides a set of functions used by OpenSSL for the implementation of various X509 and X509_CRL lookup capabilities. One instance of an X509_LOOKUP_METHOD can be associated to many instantiations of an <b>X509_LOOKUP</b> structure.</p>
<p><b>X509_LOOKUP_meth_new()</b> creates a new <b>X509_LOOKUP_METHOD</b> structure. It should be given a human-readable string containing a brief description of the lookup method.</p>
<p><b>X509_LOOKUP_meth_free()</b> destroys a <b>X509_LOOKUP_METHOD</b> structure. If the argument is NULL, nothing is done.</p>
<p><b>X509_LOOKUP_get_new_item()</b> and <b>X509_LOOKUP_set_new_item()</b> get and set the function that is called when an <b>X509_LOOKUP</b> object is created with <b>X509_LOOKUP_new()</b>. If an X509_LOOKUP_METHOD requires any per-X509_LOOKUP specific data, the supplied new_item function should allocate this data and invoke <b>X509_LOOKUP_set_method_data</b>(3).</p>
<p><b>X509_LOOKUP_get_free()</b> and <b>X509_LOOKUP_set_free()</b> get and set the function that is used to free any method data that was allocated and set from within new_item function.</p>
<p><b>X509_LOOKUP_meth_get_init()</b> and <b>X509_LOOKUP_meth_set_init()</b> get and set the function that is used to initialize the method data that was set with <b>X509_LOOKUP_set_method_data</b>(3) as part of the new_item routine.</p>
<p><b>X509_LOOKUP_meth_get_shutdown()</b> and <b>X509_LOOKUP_meth_set_shutdown()</b> get and set the function that is used to shut down the method data whose state was previously initialized in the init function.</p>
<p><b>X509_LOOKUP_meth_get_ctrl()</b> and <b>X509_LOOKUP_meth_set_ctrl()</b> get and set a function to be used to handle arbitrary control commands issued by <b>X509_LOOKUP_ctrl()</b>. The control function is given the X509_LOOKUP <b>ctx</b>, along with the arguments passed by X509_LOOKUP_ctrl. <b>cmd</b> is an arbitrary integer that defines some operation. <b>argc</b> is a pointer to an array of characters. <b>argl</b> is an integer. <b>ret</b>, if set, points to a location where any return data should be written to. How <b>argc</b> and <b>argl</b> are used depends entirely on the control function.</p>
<p><b>X509_LOOKUP_set_get_by_subject()</b>, <b>X509_LOOKUP_set_get_by_issuer_serial()</b>, <b>X509_LOOKUP_set_get_by_fingerprint()</b>, <b>X509_LOOKUP_set_get_by_alias()</b> set the functions used to retrieve an X509 or X509_CRL object by the object's subject, issuer, fingerprint, and alias respectively. These functions are given the X509_LOOKUP context, the type of the X509_OBJECT being requested, parameters related to the lookup, and an X509_OBJECT that will receive the requested object.</p>
<p>Implementations must add objects they find to the <b>X509_STORE</b> object using <b>X509_STORE_add_cert()</b> or <b>X509_STORE_add_crl()</b>. This increments its reference count. However, the <b>X509_STORE_CTX_get_by_subject</b>(3) function also increases the reference count which leads to one too many references being held. Therefore, applications should additionally call <b>X509_free()</b> or <b>X509_CRL_free()</b> to decrement the reference count again.</p>
<p>Implementations should also use either <b>X509_OBJECT_set1_X509()</b> or <b>X509_OBJECT_set1_X509_CRL()</b> to set the result. Note that this also increments the result's reference count.</p>
<p>Any method data that was created as a result of the new_item function set by <b>X509_LOOKUP_meth_set_new_item()</b> can be accessed with <b>X509_LOOKUP_get_method_data</b>(3). The <b>X509_STORE</b> object that owns the X509_LOOKUP may be accessed with <b>X509_LOOKUP_get_store</b>(3). Successful lookups should return 1, and unsuccessful lookups should return 0.</p>
<p><b>X509_LOOKUP_get_get_by_subject()</b>, <b>X509_LOOKUP_get_get_by_issuer_serial()</b>, <b>X509_LOOKUP_get_get_by_fingerprint()</b>, <b>X509_LOOKUP_get_get_by_alias()</b> retrieve the function set by the corresponding setter.</p> <h2>RETURN VALUES</h2>
<p>The <b>X509_LOOKUP_meth_set</b> functions return 1 on success or 0 on error.</p>
<p>The <b>X509_LOOKUP_meth_get</b> functions return the corresponding function pointers.</p> <h2>SEE ALSO</h2>
<p><b>X509_STORE_CTX_get_by_subject</b>(3), <b>X509_STORE_new</b>(3), <b>SSL_CTX_set_cert_store</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 1.1.0i.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
