---
title: "X509_STORE_CTX_get_obj_by_subject(3)"
name: "x509_store_ctx_get_obj_by_subject"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_ctx_get_obj_by_subject/"
description: "X509_STORE_CTX_get_by_subject, X509_STORE_CTX_get_obj_by_subject – X509 and X509_CRL lookup functions"
---

<p>X509_STORE_CTX_get_by_subject, X509_STORE_CTX_get_obj_by_subject – X509 and X509_CRL lookup functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 int X509_STORE_CTX_get_by_subject(const X509_STORE_CTX *vs,
                                   X509_LOOKUP_TYPE type,
                                   const X509_NAME *name, X509_OBJECT *ret);
 X509_OBJECT *X509_STORE_CTX_get_obj_by_subject(X509_STORE_CTX *vs,
                                                X509_LOOKUP_TYPE type,
                                                const X509_NAME *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_STORE_CTX_get_by_subject()</b> tries to find an object of given <i>type</i>, which may be <b>X509_LU_X509</b> or <b>X509_LU_CRL</b>, and subject <i>name</i> from the store in the provided store context <i>vs</i>. If found and <i>ret</i> is not NULL, it increments the reference count and stores the looked up object in <i>ret</i>.</p>
<p><b>X509_STORE_CTX_get_obj_by_subject()</b> is like <b>X509_STORE_CTX_get_by_subject()</b> but returns the found object on success, else NULL.</p> <h2>NOTES</h2>
<p>These functions are safe to use in a multithreaded environment and with lookup functions on the same store.</p>
<p>Applications sharing a store across threads should manage its lifetime with <b>X509_STORE_up_ref</b>(3) and <b>X509_STORE_free</b>(3), and must ensure that all lookup operations have completed before the store is freed. See &quot;Thread Safety&quot; in <b>X509_STORE_new</b>(3) for more discussion of the <b>X509_STORE</b> threading model.</p> <h2>RETURN VALUES</h2>
<p><b>X509_STORE_CTX_get_by_subject()</b> returns 1 if the lookup was successful, else 0.</p>
<p><b>X509_STORE_CTX_get_obj_by_subject()</b> returns an object on success, else NULL.</p> <h2>SEE ALSO</h2>
<p><b>X509_LOOKUP_meth_set_get_by_subject</b>(3), <b>X509_LOOKUP_by_subject</b>(3), <b>X509_STORE_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
