---
title: "ASN1_OBJECT_free(3)"
name: "asn1_object_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_object_free/"
description: "ASN1_OBJECT_new, ASN1_OBJECT_free – object allocation functions"
---

<p>ASN1_OBJECT_new, ASN1_OBJECT_free – object allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 void ASN1_OBJECT_free(ASN1_OBJECT *a);</code></pre><p>The following functions have been deprecated since OpenSSL 4.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> ASN1_OBJECT *ASN1_OBJECT_new(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ASN1_OBJECT</b> allocation routines, allocate and free an <b>ASN1_OBJECT</b> structure, which represents an ASN1 OBJECT IDENTIFIER.</p>
<p><b>ASN1_OBJECT_new()</b> is deprecated and exists for legacy backward compatibility reasons and always returns NULL.</p>
<p><b>ASN1_OBJECT_free()</b> frees up the <b>ASN1_OBJECT</b> structure <i>a</i>. If <i>a</i> is NULL, nothing is done.</p> <h2>NOTES</h2>
<p>Although <b>ASN1_OBJECT_new()</b> allocates a new <b>ASN1_OBJECT</b> structure it is almost never used in applications. The ASN1 object utility functions such as <b>OBJ_nid2obj()</b> are used instead.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_OBJECT_new()</b> always return NULL.</p>
<p><b>ASN1_OBJECT_free()</b> returns no value.</p> <h2>SEE ALSO</h2>
<p><b>d2i_ASN1_OBJECT</b>(3)</p> <h2>HISTORY</h2>
<p><b>ASN1_OBJECT_new()</b> was deprecated in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
