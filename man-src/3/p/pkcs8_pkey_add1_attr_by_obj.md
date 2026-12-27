---
title: "PKCS8_pkey_add1_attr_by_OBJ(3)"
name: "pkcs8_pkey_add1_attr_by_obj"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs8_pkey_add1_attr_by_obj/"
description: "PKCS8_pkey_get0_attrs, PKCS8_pkey_add1_attr, PKCS8_pkey_add1_attr_by_NID, PKCS8_pkey_add1_attr_by_OBJ – PKCS8 attribute functions"
---

<p>PKCS8_pkey_get0_attrs, PKCS8_pkey_add1_attr, PKCS8_pkey_add1_attr_by_NID, PKCS8_pkey_add1_attr_by_OBJ – PKCS8 attribute functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 const STACK_OF(X509_ATTRIBUTE) *
 PKCS8_pkey_get0_attrs(const PKCS8_PRIV_KEY_INFO *p8);
 int PKCS8_pkey_add1_attr(PKCS8_PRIV_KEY_INFO *p8, X509_ATTRIBUTE *attr);
 int PKCS8_pkey_add1_attr_by_NID(PKCS8_PRIV_KEY_INFO *p8, int nid, int type,
                                 const unsigned char *bytes, int len);
 int PKCS8_pkey_add1_attr_by_OBJ(PKCS8_PRIV_KEY_INFO *p8, const ASN1_OBJECT *obj,
                                int type, const unsigned char *bytes, int len);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS8_pkey_get0_attrs()</b> returns a const STACK of X509_ATTRIBUTE present in the passed const PKCS8_PRIV_KEY_INFO structure <b>p8</b>.</p>
<p><b>PKCS8_pkey_add1_attr()</b> adds a constructed X509_ATTRIBUTE <b>attr</b> to the existing PKCS8_PRIV_KEY_INFO structure <b>p8</b>.</p>
<p><b>PKCS8_pkey_add1_attr_by_NID()</b> and <b>PKCS8_pkey_add1_attr_by_OBJ()</b> construct a new X509_ATTRIBUTE from the passed arguments and add it to the existing PKCS8_PRIV_KEY_INFO structure <b>p8</b>.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS8_pkey_add1_attr()</b>, <b>PKCS8_pkey_add1_attr_by_NID()</b>, and <b>PKCS8_pkey_add1_attr_by_OBJ()</b> return 1 for success and 0 for failure.</p> <h2>NOTES</h2>
<p>STACK of X509_ATTRIBUTE is present in many X509-related structures and some of them have the corresponding set of similar functions.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
