---
title: "PKCS12_SAFEBAG_get0_bag_type(3)"
name: "pkcs12_safebag_get0_bag_type"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_safebag_get0_bag_type/"
description: "PKCS12_SAFEBAG_get0_attr, PKCS12_SAFEBAG_get0_type, PKCS12_SAFEBAG_get_nid, PKCS12_SAFEBAG_get_bag_nid, PKCS12_SAFEBAG_get0_bag_obj, PKCS12_SAFEBAG_get0_bag_type, PKCS12_SAFEBAG_get1_cert_ex, PKCS12_SAFEBAG_get1_cert, PKCS12_SAFEBAG_get1_crl_ex, PKCS12_SAFEBAG_get1_crl, PKCS12_SAFEBAG_get0_safes, PKCS12_SAFEBAG_get0_p8inf, PKCS12_SAFEBAG_get0_pkcs8 – Get objects from a PKCS#12 safeBag"
---

<p>PKCS12_SAFEBAG_get0_attr, PKCS12_SAFEBAG_get0_type, PKCS12_SAFEBAG_get_nid, PKCS12_SAFEBAG_get_bag_nid, PKCS12_SAFEBAG_get0_bag_obj, PKCS12_SAFEBAG_get0_bag_type, PKCS12_SAFEBAG_get1_cert_ex, PKCS12_SAFEBAG_get1_cert, PKCS12_SAFEBAG_get1_crl_ex, PKCS12_SAFEBAG_get1_crl, PKCS12_SAFEBAG_get0_safes, PKCS12_SAFEBAG_get0_p8inf, PKCS12_SAFEBAG_get0_pkcs8 - Get objects from a PKCS#12 safeBag</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 const ASN1_TYPE *PKCS12_SAFEBAG_get0_attr(const PKCS12_SAFEBAG *bag,
                                           int attr_nid);
 const ASN1_OBJECT *PKCS12_SAFEBAG_get0_type(const PKCS12_SAFEBAG *bag);
 int PKCS12_SAFEBAG_get_nid(const PKCS12_SAFEBAG *bag);
 int PKCS12_SAFEBAG_get_bag_nid(const PKCS12_SAFEBAG *bag);
 const ASN1_TYPE *PKCS12_SAFEBAG_get0_bag_obj(const PKCS12_SAFEBAG *bag);
 const ASN1_OBJECT *PKCS12_SAFEBAG_get0_bag_type(const PKCS12_SAFEBAG *bag);
 X509_CRL *PKCS12_SAFEBAG_get1_cert_ex(const PKCS12_SAFEBAG *bag,
                                       OSSL_LIB_CTX *libctx, const char *propq);
 X509 *PKCS12_SAFEBAG_get1_cert(const PKCS12_SAFEBAG *bag);
 X509_CRL *PKCS12_SAFEBAG_get1_crl_ex(const PKCS12_SAFEBAG *bag,
                                      OSSL_LIB_CTX *libctx, const char *propq);
 X509_CRL *PKCS12_SAFEBAG_get1_crl(const PKCS12_SAFEBAG *bag);
 const STACK_OF(PKCS12_SAFEBAG) *PKCS12_SAFEBAG_get0_safes(const PKCS12_SAFEBAG *bag);
 const PKCS8_PRIV_KEY_INFO *PKCS12_SAFEBAG_get0_p8inf(const PKCS12_SAFEBAG *bag);
 const X509_SIG *PKCS12_SAFEBAG_get0_pkcs8(const PKCS12_SAFEBAG *bag);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_SAFEBAG_get0_attr()</b> gets the attribute value corresponding to the <b>attr_nid</b>.</p>
<p><b>PKCS12_SAFEBAG_get0_type()</b> gets the <b>safeBag</b> type as an OID, whereas <b>PKCS12_SAFEBAG_get_nid()</b> gets the <b>safeBag</b> type as an NID, which could be <b>NID_certBag</b>, <b>NID_crlBag</b>, <b>NID_keyBag</b>, <b>NID_secretBag</b>, <b>NID_safeContentsBag</b> or <b>NID_pkcs8ShroudedKeyBag</b>.</p>
<p><b>PKCS12_SAFEBAG_get_bag_nid()</b> gets the type of the object contained within the <b>PKCS12_SAFEBAG</b>. This corresponds to the bag type for most bags, but can be arbitrary for <b>secretBag</b>s. <b>PKCS12_SAFEBAG_get0_bag_type()</b> gets this type as an OID.</p>
<p><b>PKCS12_SAFEBAG_get0_bag_obj()</b> retrieves the object contained within the safeBag.</p>
<p><b>PKCS12_SAFEBAG_get1_cert_ex()</b> and <b>PKCS12_SAFEBAG_get1_crl_ex()</b> return new <b>X509</b> or <b>X509_CRL</b> objects from the item in the safeBag. <i>libctx</i> and <i>propq</i> are used when fetching algorithms, and may optionally be set to NULL.</p>
<p><b>PKCS12_SAFEBAG_get1_cert()</b> and <b>PKCS12_SAFEBAG_get1_crl()</b> are the same as <b>PKCS12_SAFEBAG_get1_cert_ex()</b> and <b>PKCS12_SAFEBAG_get1_crl_ex()</b> and set the <i>libctx</i> and <i>prop</i> to NULL. This will use the default library context.</p>
<p><b>PKCS12_SAFEBAG_get0_p8inf()</b> and <b>PKCS12_SAFEBAG_get0_pkcs8()</b> return the PKCS8 object from a PKCS8shroudedKeyBag or a keyBag.</p>
<p><b>PKCS12_SAFEBAG_get0_safes()</b> retrieves the set of <b>safeBags</b> contained within a safeContentsBag.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_SAFEBAG_get_nid()</b> and <b>PKCS12_SAFEBAG_get_bag_nid()</b> return the NID of the safeBag or bag object, or -1 if there is no corresponding NID. Other functions return a valid object of the specified type or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_create</b>(3), <b>PKCS12_add_safe</b>(3), <b>PKCS12_add_safes</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>PKCS12_SAFEBAG_get1_cert_ex()</b> and <b>PKCS12_SAFEBAG_get1_crl_ex()</b> were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
