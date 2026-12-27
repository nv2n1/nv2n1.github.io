---
title: "ASN1_BIT_STRING_free(3)"
name: "asn1_bit_string_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_bit_string_free/"
description: "ASN1_BIT_STRING_new, ASN1_BIT_STRING_free – ASN1_BIT_STRING allocation functions"
---

<p>ASN1_BIT_STRING_new, ASN1_BIT_STRING_free – ASN1_BIT_STRING allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_BIT_STRING *ASN1_BIT_STRING_new(void);
 void ASN1_BIT_STRING_free(ASN1_BIT_STRING *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>ASN1_BIT_STRING_new()</b> returns an allocated <b>ASN1_BIT_STRING</b> structure.</p>
<p><b>ASN1_BIT_STRING_free()</b> frees up a single <b>ASN1_BIT_STRING</b> object. If the argument is NULL, nothing is done.</p>
<p><b>ASN1_BIT_STRING</b> structure representing the ASN.1 BIT_STRING type.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_BIT_STRING_new()</b> return a valid <b>ASN1_BIT_STRING</b> structure or NULL if an error occurred.</p>
<p><b>ASN1_BIT_STRING_free()</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
