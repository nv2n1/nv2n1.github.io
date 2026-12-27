---
title: "X509_EXTENSION_create_by_NID(3)"
name: "x509_extension_create_by_nid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_extension_create_by_nid/"
description: "X509_EXTENSION_set_object, X509_EXTENSION_set_critical, X509_EXTENSION_set_data, X509_EXTENSION_create_by_NID, X509_EXTENSION_create_by_OBJ, X509_EXTENSION_get_object, X509_EXTENSION_get_critical, X509_EXTENSION_get_data – extension utility functions"
---

<p>X509_EXTENSION_set_object, X509_EXTENSION_set_critical, X509_EXTENSION_set_data, X509_EXTENSION_create_by_NID, X509_EXTENSION_create_by_OBJ, X509_EXTENSION_get_object, X509_EXTENSION_get_critical, X509_EXTENSION_get_data - extension utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> int X509_EXTENSION_set_object(X509_EXTENSION *ex, const ASN1_OBJECT *obj);
 int X509_EXTENSION_set_critical(X509_EXTENSION *ex, int crit);
 int X509_EXTENSION_set_data(X509_EXTENSION *ex, const ASN1_OCTET_STRING *data);
 X509_EXTENSION *X509_EXTENSION_create_by_NID(X509_EXTENSION **ex,
                                              int nid, int crit,
                                              ASN1_OCTET_STRING *data);
 X509_EXTENSION *X509_EXTENSION_create_by_OBJ(X509_EXTENSION **ex,
                                              const ASN1_OBJECT *obj, int crit,
                                              ASN1_OCTET_STRING *data);
 const ASN1_OBJECT *X509_EXTENSION_get_object(const X509_EXTENSION *ex);
 int X509_EXTENSION_get_critical(const X509_EXTENSION *ex);
 const ASN1_OCTET_STRING *X509_EXTENSION_get_data(const X509_EXTENSION *ne);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_EXTENSION_set_object()</b> sets the extension type of <b>ex</b> to <b>obj</b>. The <b>obj</b> pointer is duplicated internally so <b>obj</b> should be freed up after use.</p>
<p><b>X509_EXTENSION_set_critical()</b> sets the criticality of <b>ex</b> to <b>crit</b>. If <b>crit</b> is zero the extension in non-critical otherwise it is critical.</p>
<p><b>X509_EXTENSION_set_data()</b> sets the data in extension <b>ex</b> to <b>data</b>. The <b>data</b> pointer is duplicated internally.</p>
<p><b>X509_EXTENSION_create_by_NID()</b> creates an extension of type <b>nid</b>, criticality <b>crit</b> using data <b>data</b>. The created extension is returned and written to <b>*ex</b> reusing or allocating a new extension if necessary so <b>*ex</b> should either be <b>NULL</b> or a valid <b>X509_EXTENSION</b> structure it must <b>not</b> be an uninitialised pointer.</p>
<p><b>X509_EXTENSION_create_by_OBJ()</b> is identical to <b>X509_EXTENSION_create_by_NID()</b> except it creates and extension using <b>obj</b> instead of a NID.</p>
<p><b>X509_EXTENSION_get_object()</b> returns the extension type of <b>ex</b> as an <b>ASN1_OBJECT</b> pointer. The returned pointer is an internal value which must not be freed up.</p>
<p><b>X509_EXTENSION_get_critical()</b> returns the criticality of extension <b>ex</b> it returns <b>1</b> for critical and <b>0</b> for non-critical.</p>
<p><b>X509_EXTENSION_get_data()</b> returns the data of extension <b>ex</b>. The returned pointer is an internal value which must not be freed up.</p> <h2>NOTES</h2>
<p>These functions manipulate the contents of an extension directly. Most applications will want to parse or encode and add an extension: they should use the extension encode and decode functions instead such as <b>X509_add1_ext_i2d()</b> and <b>X509_get_ext_d2i()</b>.</p>
<p>The <b>data</b> associated with an extension is the extension encoding in an <b>ASN1_OCTET_STRING</b> structure.</p> <h2>RETURN VALUES</h2>
<p><b>X509_EXTENSION_set_object()</b> <b>X509_EXTENSION_set_critical()</b> and <b>X509_EXTENSION_set_data()</b> return <b>1</b> for success and <b>0</b> for failure.</p>
<p><b>X509_EXTENSION_create_by_NID()</b> and <b>X509_EXTENSION_create_by_OBJ()</b> return an <b>X509_EXTENSION</b> pointer or <b>NULL</b> if an error occurs.</p>
<p><b>X509_EXTENSION_get_object()</b> returns an <b>ASN1_OBJECT</b> pointer.</p>
<p><b>X509_EXTENSION_get_critical()</b> returns <b>0</b> for non-critical and <b>1</b> for critical.</p>
<p><b>X509_EXTENSION_get_data()</b> returns an <b>ASN1_OCTET_STRING</b> pointer.</p> <h2>SEE ALSO</h2>
<p><b>X509V3_get_d2i</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
