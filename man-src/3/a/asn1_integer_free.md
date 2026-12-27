---
title: "ASN1_INTEGER_free(3)"
name: "asn1_integer_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_integer_free/"
description: "ASN1_INTEGER_new, ASN1_INTEGER_free – ASN1_INTEGER allocation functions"
---

<p>ASN1_INTEGER_new, ASN1_INTEGER_free – ASN1_INTEGER allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_INTEGER *ASN1_INTEGER_new(void);
 void ASN1_INTEGER_free(ASN1_INTEGER *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>ASN1_INTEGER_new()</b> returns an allocated <b>ASN1_INTEGER</b> structure.</p>
<p><b>ASN1_INTEGER_free()</b> frees up a single <b>ASN1_INTEGER</b> object. If the argument is NULL, nothing is done.</p>
<p><b>ASN1_INTEGER</b> structure representing the ASN.1 INTEGER type</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_INTEGER_new()</b> return a valid <b>ASN1_INTEGER</b> structure or NULL if an error occurred.</p>
<p><b>ASN1_INTEGER_free()</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
