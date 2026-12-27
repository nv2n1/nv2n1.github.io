---
title: "EVP_PKEY_add1_attr_by_NID(3)"
name: "evp_pkey_add1_attr_by_nid"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_add1_attr_by_nid/"
description: "EVP_PKEY_get_attr, EVP_PKEY_get_attr_count, EVP_PKEY_get_attr_by_NID, EVP_PKEY_get_attr_by_OBJ, EVP_PKEY_delete_attr, EVP_PKEY_add1_attr, EVP_PKEY_add1_attr_by_OBJ, EVP_PKEY_add1_attr_by_NID, EVP_PKEY_add1_attr_by_txt – EVP_PKEY X509_ATTRIBUTE functions"
---

<p>EVP_PKEY_get_attr, EVP_PKEY_get_attr_count, EVP_PKEY_get_attr_by_NID, EVP_PKEY_get_attr_by_OBJ, EVP_PKEY_delete_attr, EVP_PKEY_add1_attr, EVP_PKEY_add1_attr_by_OBJ, EVP_PKEY_add1_attr_by_NID, EVP_PKEY_add1_attr_by_txt - EVP_PKEY X509_ATTRIBUTE functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int EVP_PKEY_get_attr_count(const EVP_PKEY *key);
 int EVP_PKEY_get_attr_by_NID(const EVP_PKEY *key, int nid, int lastpos);
 int EVP_PKEY_get_attr_by_OBJ(const EVP_PKEY *key, const ASN1_OBJECT *obj,
                              int lastpos);
 X509_ATTRIBUTE *EVP_PKEY_get_attr(const EVP_PKEY *key, int loc);
 X509_ATTRIBUTE *EVP_PKEY_delete_attr(EVP_PKEY *key, int loc);
 int EVP_PKEY_add1_attr(EVP_PKEY *key, X509_ATTRIBUTE *attr);
 int EVP_PKEY_add1_attr_by_OBJ(EVP_PKEY *key,
                               const ASN1_OBJECT *obj, int type,
                               const unsigned char *bytes, int len);
 int EVP_PKEY_add1_attr_by_NID(EVP_PKEY *key,
                               int nid, int type,
                               const unsigned char *bytes, int len);
 int EVP_PKEY_add1_attr_by_txt(EVP_PKEY *key,
                               const char *attrname, int type,
                               const unsigned char *bytes, int len);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used by <b>PKCS12</b>.</p>
<p><b>EVP_PKEY_get_attr_by_OBJ()</b> finds the location of the first matching object <i>obj</i> in the <i>key</i> attribute list. The search starts at the position after <i>lastpos</i>. If the returned value is positive then it can be used on the next call to <b>EVP_PKEY_get_attr_by_OBJ()</b> as the value of <i>lastpos</i> in order to iterate through the remaining attributes. <i>lastpos</i> can be set to any negative value on the first call, in order to start searching from the start of the attribute list.</p>
<p><b>EVP_PKEY_get_attr_by_NID()</b> is similar to <b>EVP_PKEY_get_attr_by_OBJ()</b> except that it passes the numerical identifier (NID) <i>nid</i> associated with the object. See &lt;openssl/obj_mac.h&gt; for a list of NID_*.</p>
<p><b>EVP_PKEY_get_attr()</b> returns the <b>X509_ATTRIBUTE</b> object at index <i>loc</i> in the <i>key</i> attribute list. <i>loc</i> should be in the range from 0 to <b>EVP_PKEY_get_attr_count()</b> - 1.</p>
<p><b>EVP_PKEY_delete_attr()</b> removes the <b>X509_ATTRIBUTE</b> object at index <i>loc</i> in the <i>key</i> attribute list.</p>
<p><b>EVP_PKEY_add1_attr()</b> pushes a copy of the passed in <b>X509_ATTRIBUTE</b> object to the <i>key</i> attribute list. A new <i>key</i> attribute list is created if required. An error occurs if either <i>attr</i> is NULL, or the attribute already exists.</p>
<p><b>EVP_PKEY_add1_attr_by_OBJ()</b> creates a new <b>X509_ATTRIBUTE</b> using <b>X509_ATTRIBUTE_set1_object()</b> and <b>X509_ATTRIBUTE_set1_data()</b> to assign a new <i>obj</i> with type <i>type</i> and data <i>bytes</i> of length <i>len</i> and then pushes it to the <i>key</i> object's attribute list. If <i>obj</i> already exists in the attribute list then an error occurs.</p>
<p><b>EVP_PKEY_add1_attr_by_NID()</b> is similar to <b>EVP_PKEY_add1_attr_by_OBJ()</b> except that it passes the numerical identifier (NID) <i>nid</i> associated with the object. See &lt;openssl/obj_mac.h&gt; for a list of NID_*.</p>
<p><b>EVP_PKEY_add1_attr_by_txt()</b> is similar to <b>EVP_PKEY_add1_attr_by_OBJ()</b> except that it passes a name <i>attrname</i> associated with the object. See &lt;openssl/obj_mac.h&gt; for a list of SN_* names.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_get_attr_count()</b> returns the number of attributes in the <i>key</i> object attribute list or -1 if the attribute list is NULL.</p>
<p><b>EVP_PKEY_get_attr_by_OBJ()</b> returns -1 if either the list is empty OR the object is not found, otherwise it returns the location of the object in the list.</p>
<p><b>EVP_PKEY_get_attr_by_NID()</b> is similar to <b>EVP_PKEY_get_attr_by_OBJ()</b>, except that it returns -2 if the <i>nid</i> is not known by OpenSSL.</p>
<p><b>EVP_PKEY_get_attr()</b> returns either a <b>X509_ATTRIBUTE</b> or NULL if there is a error.</p>
<p><b>EVP_PKEY_delete_attr()</b> returns either the removed <b>X509_ATTRIBUTE</b> or NULL if there is a error.</p>
<p><b>EVP_PKEY_add1_attr()</b>, <b>EVP_PKEY_add1_attr_by_OBJ()</b>, <b>EVP_PKEY_add1_attr_by_NID()</b> and <b>EVP_PKEY_add1_attr_by_txt()</b> return 1 on success or 0 otherwise.</p> <h2>NOTES</h2>
<p>A <b>EVP_PKEY</b> object's attribute list is initially NULL. All the above functions listed will return an error unless <b>EVP_PKEY_add1_attr()</b> is called. All functions listed assume that the <i>key</i> is not NULL.</p> <h2>SEE ALSO</h2>
<p><b>X509_ATTRIBUTE</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
