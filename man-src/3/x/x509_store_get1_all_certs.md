---
title: "X509_STORE_get1_all_certs(3)"
name: "x509_store_get1_all_certs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_get1_all_certs/"
description: "X509_STORE_get0_param, X509_STORE_set1_param, X509_STORE_get1_objects, X509_STORE_get0_objects, X509_STORE_get1_all_certs – X509_STORE setter and getter functions"
---

<p>X509_STORE_get0_param, X509_STORE_set1_param, X509_STORE_get1_objects, X509_STORE_get0_objects, X509_STORE_get1_all_certs – X509_STORE setter and getter functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 X509_VERIFY_PARAM *X509_STORE_get0_param(const X509_STORE *xs);
 int X509_STORE_set1_param(X509_STORE *xs, const X509_VERIFY_PARAM *pm);
 STACK_OF(X509_OBJECT) *X509_STORE_get1_objects(X509_STORE *xs);
 STACK_OF(X509_OBJECT) *X509_STORE_get0_objects(const X509_STORE *xs);
 STACK_OF(X509) *X509_STORE_get1_all_certs(X509_STORE *xs);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_STORE_set1_param()</b> sets the verification parameters to <i>pm</i> for <i>xs</i>.</p>
<p><b>X509_STORE_get0_param()</b> retrieves an internal pointer to the verification parameters for <i>xs</i>. The returned pointer must not be freed by the calling application</p>
<p><b>X509_STORE_get1_objects()</b> returns a snapshot of all objects in the store's X509 cache. The cache contains <b>X509</b> and <b>X509_CRL</b> objects. The caller is responsible for freeing the returned list, using sk_X509_OBJECT_pop_free(sk, X509_OBJECT_free).</p>
<p><b>X509_STORE_get0_objects()</b> was deprecated in OpenSSL 4.0. Applications should instead use <b>X509_STORE_get1_objects()</b> to avoid potential issues associated with <b>X509_STORE_get0_objects()</b>. The <b>X509_STORE_get0_objects()</b> returns an internal pointer to the store's cache of X509 and X509_CRL objects. This pointer references internal data structures and must not be freed by the application. Since the returned pointer exposes shared internal state, its use in multithreaded contexts is inherently unsafe without external synchronisation. When a store is shared across threads, callers are required to acquire the store lock via <b>X509_STORE_lock()</b> before invoking <b>X509_STORE_get0_objects()</b>.</p>
<p><b>X509_STORE_get1_all_certs()</b> returns a list of all certificates in the store. The caller is responsible for freeing the returned list with <b>OSSL_STACK_OF_X509_free()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_STORE_get0_param()</b> returns a pointer to an <b>X509_VERIFY_PARAM</b> structure.</p>
<p><b>X509_STORE_set1_param()</b> returns 1 for success and 0 for failure.</p>
<p><b>X509_STORE_get1_objects()</b> returns a pointer to a stack of the retrieved objects on success, else NULL.</p>
<p><b>X509_STORE_get0_objects()</b> returns a pointer to a stack of <b>X509_OBJECT</b>.</p>
<p><b>X509_STORE_get1_all_certs()</b> returns a pointer to a stack of the retrieved certificates on success, else NULL.</p> <h2>SEE ALSO</h2>
<p><b>DEFINE_STACK_OF</b>(3), <b>X509_STORE_new</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_STORE_get0_param</b> and <b>X509_STORE_get0_objects</b> were added in OpenSSL 1.1.0. <b>X509_STORE_get1_certs</b> was added in OpenSSL 3.0. <b>X509_STORE_get1_objects</b> was added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
