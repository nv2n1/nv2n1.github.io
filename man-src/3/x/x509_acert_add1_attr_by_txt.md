---
title: "X509_ACERT_add1_attr_by_txt(3)"
name: "x509_acert_add1_attr_by_txt"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_add1_attr_by_txt/"
description: "X509_ACERT_add1_attr, X509_ACERT_add1_attr_by_NID, X509_ACERT_add1_attr_by_OBJ, X509_ACERT_add1_attr_by_txt, X509_ACERT_delete_attr – X509_ACERT attribute functions"
---

<p>X509_ACERT_add1_attr, X509_ACERT_add1_attr_by_NID, X509_ACERT_add1_attr_by_OBJ, X509_ACERT_add1_attr_by_txt, X509_ACERT_delete_attr – X509_ACERT attribute functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_acert.h&gt;
 int X509_ACERT_add1_attr(X509_ACERT *x, X509_ATTRIBUTE *attr);
 int X509_ACERT_add1_attr_by_NID(X509_ACERT *x, int nid, int type,
                                 const void *bytes, int len);
 int X509_ACERT_add1_attr_by_OBJ(X509_ACERT *x, const ASN1_OBJECT *obj,
                                 int type, const void *bytes, int len);
 int X509_ACERT_add1_attr_by_txt(X509_ACERT *x, const char *attrname, int type,
                                 const unsigned char *bytes, int len);
 X509_ATTRIBUTE *X509_ACERT_delete_attr(X509_ACERT *x, int loc);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_ACERT_add1_attr()</b> adds a constructed X509_ATTRIBUTE <b>attr</b> to the existing X509_ACERT structure <b>x</b>.</p>
<p><b>X509_ACERT_add1_attr_by_NID()</b> and <b>X509_ACERT_add1_attr_by_OBJ()</b> add an attribute of type <i>nid</i> or <i>obj</i> with a value of ASN1 type <i>type</i> constructed using <i>len</i> bytes from <i>bytes</i>.</p>
<p><b>X509_ACERT_add1_attr_by_txt()</b> adds an attribute of type <i>attrname</i> with a value of ASN1 type <i>type</i> constructed using <i>len</i> bytes from <i>bytes</i>.</p>
<p><b>X509_ACERT_delete_attr()</b> will delete the <i>loc</i>th attribute from <i>x</i> and return a pointer to it or NULL if there are fewer than <i>loc</i> attributes contained in <i>x</i>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_ACERT_add1_attr()</b>, <b>X509_ACERT_add1_attr_by_NID()</b>, and <b>X509_ACERT_add1_attr_by_OBJ()</b> return 1 for success and 0 for failure.</p>
<p><b>X509_ACERT_delete_attr()</b> returns a <b>X509_ATTRIBUTE</b> pointer on success or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>X509_ACERT_get_attr_count</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_ACERT_add1_attr()</b>, <b>X509_ACERT_add1_attr_by_NID()</b>, <b>X509_ACERT_add1_attr_by_OBJ()</b>, <b>X509_ACERT_add1_attr_by_txt()</b> and <b>X509_ACERT_delete_attr()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
