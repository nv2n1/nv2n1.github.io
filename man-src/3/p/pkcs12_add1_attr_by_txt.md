---
title: "PKCS12_add1_attr_by_txt(3)"
name: "pkcs12_add1_attr_by_txt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_add1_attr_by_txt/"
description: "PKCS12_add1_attr_by_NID, PKCS12_add1_attr_by_txt – Add an attribute to a PKCS#12 safeBag structure"
---

<p>PKCS12_add1_attr_by_NID, PKCS12_add1_attr_by_txt – Add an attribute to a PKCS#12 safeBag structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 int PKCS12_add1_attr_by_NID(PKCS12_SAFEBAG *bag, int nid, int type,
                             const unsigned char *bytes, int len);
 int PKCS12_add1_attr_by_txt(PKCS12_SAFEBAG *bag, const char *attrname, int type,
                             const unsigned char *bytes, int len);</code></pre><h2>DESCRIPTION</h2>
<p>These functions add a PKCS#12 Attribute to the Attribute Set of the <b>bag</b>.</p>
<p><b>PKCS12_add1_attr_by_NID()</b> adds an attribute of type <b>nid</b> with a value of ASN1 type <b>type</b> constructed using <b>len</b> bytes from <b>bytes</b>.</p>
<p><b>PKCS12_add1_attr_by_txt()</b> adds an attribute of type <b>attrname</b> with a value of ASN1 type <b>type</b> constructed using <b>len</b> bytes from <b>bytes</b>.</p> <h2>NOTES</h2>
<p>These functions do not check whether an existing attribute of the same type is present. There can be multiple attributes with the same type assigned to a safeBag.</p>
<p>Both functions were added in OpenSSL 3.0.</p> <h2>RETURN VALUES</h2>
<p>A return value of 1 indicates success, 0 indicates failure.</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_create</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
