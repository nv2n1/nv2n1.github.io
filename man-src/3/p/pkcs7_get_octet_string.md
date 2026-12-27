---
title: "PKCS7_get_octet_string(3)"
name: "pkcs7_get_octet_string"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs7_get_octet_string/"
description: "PKCS7_get_octet_string – return octet string from a PKCS#7 envelopedData structure"
---

<p>PKCS7_get_octet_string – return octet string from a PKCS#7 envelopedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 ASN1_OCTET_STRING *PKCS7_get_octet_string(PKCS7 *p7);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS7_get_octet_string()</b> returns a pointer to an ASN1 octet string from a PKCS#7 envelopedData structure or <b>NULL</b> if the structure cannot be parsed.</p> <h2>NOTES</h2>
<p>As the <b>0</b> implies, <b>PKCS7_get_octet_string()</b> returns internal pointers which should not be freed by the caller.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS7_get_octet_string()</b> returns an ASN1_OCTET_STRING pointer.</p> <h2>SEE ALSO</h2>
<p><b>PKCS7_type_is_data</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
