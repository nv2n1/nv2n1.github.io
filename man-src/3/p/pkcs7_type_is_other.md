---
title: "PKCS7_type_is_other(3)"
name: "pkcs7_type_is_other"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs7_type_is_other/"
description: "PKCS7_type_is_other – determine content type of PKCS#7 envelopedData structure"
---

<p>PKCS7_type_is_other – determine content type of PKCS#7 envelopedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 int PKCS7_type_is_other(PKCS7 *p7);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS7_type_is_other()</b> returns the whether the content type of a PKCS#7 envelopedData structure is one of the following content types:</p>
<p>NID_pkcs7_data NID_pkcs7_signed NID_pkcs7_enveloped NID_pkcs7_signedAndEnveloped NID_pkcs7_digest NID_pkcs7_encrypted</p> <h2>RETURN VALUES</h2>
<p><b>PKCS7_type_is_other()</b> returns either 0 if the content type is matched or 1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>PKCS7_type_is_data</b>(3), <b>PKCS7_get_octet_string</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
