---
title: "X509_REQ_add_extensions_nid(3)"
name: "x509_req_add_extensions_nid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_req_add_extensions_nid/"
description: "X509_REQ_get_extensions, X509_REQ_add_extensions, X509_REQ_add_extensions_nid – handle X.509 extension attributes of a CSR"
---

<p>X509_REQ_get_extensions, X509_REQ_add_extensions, X509_REQ_add_extensions_nid – handle X.509 extension attributes of a CSR</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 STACK_OF(X509_EXTENSION) *X509_REQ_get_extensions(const X509_REQ *req);
 int X509_REQ_add_extensions(X509_REQ *req, const STACK_OF(X509_EXTENSION) *exts);
 int X509_REQ_add_extensions_nid(X509_REQ *req,
                                 const STACK_OF(X509_EXTENSION) *exts, int nid);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_REQ_get_extensions()</b> returns the first list of X.509 extensions found in the attributes of <i>req</i>. The returned list is empty if there are no such extensions in <i>req</i>. The caller is responsible for freeing the list obtained.</p>
<p><b>X509_REQ_add_extensions_nid()</b> adds to <i>req</i> a list of X.509 extensions <i>exts</i>, using <i>nid</i> to identify the extensions attribute. <i>req</i> is unchanged if <i>exts</i> is NULL or an empty list. This function may be called more than once on the same <i>req</i> and <i>nid</i>. In such case any previous extensions are augmented, where an extension to be added that has the same OID as a pre-existing one replaces this earlier one.</p>
<p><b>X509_REQ_add_extensions()</b> is like <b>X509_REQ_add_extensions_nid()</b> except that the default <b>NID_ext_req</b> is used.</p> <h2>RETURN VALUES</h2>
<p><b>X509_REQ_get_extensions()</b> returns a pointer to <b>STACK_OF(X509_EXTENSION)</b> or NULL on error.</p>
<p><b>X509_REQ_add_extensions()</b> and <b>X509_REQ_add_extensions_nid()</b> return 1 on success, 0 on error.</p> <h2>HISTORY</h2>
<p><b>X509_REQ_get_extensions()</b> was constified in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
