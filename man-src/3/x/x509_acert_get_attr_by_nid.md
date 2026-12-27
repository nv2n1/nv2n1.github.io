---
title: "X509_ACERT_get_attr_by_NID(3)"
name: "x509_acert_get_attr_by_nid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_get_attr_by_nid/"
description: "X509_ACERT_get_attr, X509_ACERT_get_attr_by_NID, X509_ACERT_get_attr_by_OBJ, X509_ACERT_get_attr_count – Retrieve attributes from an X509_ACERT structure"
---

<p>X509_ACERT_get_attr, X509_ACERT_get_attr_by_NID, X509_ACERT_get_attr_by_OBJ, X509_ACERT_get_attr_count – Retrieve attributes from an X509_ACERT structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_acert.h&gt;
 X509_ATTRIBUTE *X509_ACERT_get_attr(const X509_ACERT *x, int loc);
 int X509_ACERT_get_attr_by_NID(const X509_ACERT *x, int nid, int lastpos);
 int X509_ACERT_get_attr_by_OBJ(const X509_ACERT *x, const ASN1_OBJECT *obj,
                                int lastpos);
 int X509_ACERT_get_attr_count(const X509_ACERT *x);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_ACERT_get0_attr()</b> retrieves the <i>loc</i>th <b>X509_ATTRIBUTE</b> from an <b>X509_ACERT</b> <i>x</i>. <b>X509_ACERT_get_attr_count()</b> returns the total number of attributes in the <b>X509_ACERT</b>.</p>
<p><b>X509_ACERT_get_attr_by_NID()</b> and <b>X509_ACERT_get_attr_by_OBJ()</b> retrieve the next attribute location matching <i>nid</i> or <i>obj</i> after <i>lastpos</i>. <i>lastpos</i> should initially be set to -1. If there are no more entries -1 is returned. If <i>nid</i> is invalid (doesn't correspond to a valid OID) then -2 is returned.</p> <h2>RETURN VALUES</h2>
<p><b>X509_ACERT_get0_attr()</b> return a <b>X509_ATTRIBUTE</b> from an attribute certificate, or NULL if the specified attribute is not found.</p>
<p><b>X509_ACERT_get_attr_by_NID()</b> and <b>X509_ACERT_get_attr_by_OBJ()</b> return the location of the next attribute requested or -1 if not found. <b>X509_ACERT_get_attr_by_NID()</b> can also return -2 if the supplied NID is invalid.</p>
<p><b>X509_ACERT_get_attr_count()</b> returns the number of attributes in the given attribute certificate.</p> <h2>HISTORY</h2>
<p><b>X509_ACERT_get0_attr()</b>, <b>X509_ACERT_get_attr_by_NID()</b>, <b>X509_ACERT_get_attr_by_OBJ()</b> and <b>X509_ACERT_get_attr_count()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
