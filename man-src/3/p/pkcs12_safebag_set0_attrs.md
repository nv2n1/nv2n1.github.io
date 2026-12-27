---
title: "PKCS12_SAFEBAG_set0_attrs(3)"
name: "pkcs12_safebag_set0_attrs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_safebag_set0_attrs/"
description: "PKCS12_SAFEBAG_set0_attrs – Set attributes for a PKCS#12 safeBag"
---

<p>PKCS12_SAFEBAG_set0_attrs – Set attributes for a PKCS#12 safeBag</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 void PKCS12_SAFEBAG_set0_attrs(PKCS12_SAFEBAG *bag, STACK_OF(X509_ATTRIBUTE) *attrs);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_SAFEBAG_set0_attrs()</b> assigns the stack of <b>X509_ATTRIBUTE</b>s to a PKCS#12 safeBag. <i>bag</i> is the <b>PKCS12_SAFEBAG</b> to assign the attributes to.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_SAFEBAG_set0_attrs()</b> does not return a value.</p> <h2>HISTORY</h2>
<p>This function was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
