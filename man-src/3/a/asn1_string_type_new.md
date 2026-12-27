---
title: "ASN1_STRING_type_new(3)"
name: "asn1_string_type_new"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_string_type_new/"
description: "ASN1_STRING_new, ASN1_STRING_type_new, ASN1_STRING_free – ASN1_STRING allocation functions"
---

<p>ASN1_STRING_new, ASN1_STRING_type_new, ASN1_STRING_free – ASN1_STRING allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_STRING *ASN1_STRING_new(void);
 ASN1_STRING *ASN1_STRING_type_new(int type);
 void ASN1_STRING_free(ASN1_STRING *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>ASN1_STRING_new()</b> returns an allocated <b>ASN1_STRING</b> structure. Its type is undefined.</p>
<p><b>ASN1_STRING_type_new()</b> returns an allocated <b>ASN1_STRING</b> structure of type <i>type</i>.</p>
<p><b>ASN1_STRING_free()</b> frees up <i>a</i>. If <i>a</i> is NULL nothing is done.</p> <h2>NOTES</h2>
<p>Other string types call the <b>ASN1_STRING</b> functions. For example <b>ASN1_OCTET_STRING_new()</b> calls ASN1_STRING_type_new(V_ASN1_OCTET_STRING).</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_STRING_new()</b> and <b>ASN1_STRING_type_new()</b> return a valid <b>ASN1_STRING</b> structure or NULL if an error occurred.</p>
<p><b>ASN1_STRING_free()</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
