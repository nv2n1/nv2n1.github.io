---
title: "PKCS12_SAFEBAG_get0_attrs(3)"
name: "pkcs12_safebag_get0_attrs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_safebag_get0_attrs/"
description: "PKCS12_SAFEBAG_get0_attrs, PKCS12_get_attr_gen – Retrieve attributes from a PKCS#12 safeBag"
---

<p>PKCS12_SAFEBAG_get0_attrs, PKCS12_get_attr_gen – Retrieve attributes from a PKCS#12 safeBag</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 const STACK_OF(X509_ATTRIBUTE) *PKCS12_SAFEBAG_get0_attrs(const PKCS12_SAFEBAG *bag);
 const ASN1_TYPE *PKCS12_get_attr_gen(const STACK_OF(X509_ATTRIBUTE) *attrs,
                                      int attr_nid);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_SAFEBAG_get0_attrs()</b> retrieves the stack of <b>X509_ATTRIBUTE</b>s from a PKCS#12 safeBag. <i>bag</i> is the <b>PKCS12_SAFEBAG</b> to retrieve the attributes from.</p>
<p><b>PKCS12_get_attr_gen()</b> retrieves an attribute by NID from a stack of <b>X509_ATTRIBUTE</b>s. <i>attr_nid</i> is the NID of the attribute to retrieve.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_SAFEBAG_get0_attrs()</b> returns the stack of <b>X509_ATTRIBUTE</b>s from a PKCS#12 safeBag, which could be empty.</p>
<p><b>PKCS12_get_attr_gen()</b> returns an <b>ASN1_TYPE</b> object containing the attribute, or NULL if the attribute was either not present or an error occurred.</p>
<p><b>PKCS12_get_attr_gen()</b> does not allocate a new attribute. The returned attribute is still owned by the <b>PKCS12_SAFEBAG</b> in which it resides.</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_get_friendlyname</b>(3), <b>PKCS12_add_friendlyname_asc</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
