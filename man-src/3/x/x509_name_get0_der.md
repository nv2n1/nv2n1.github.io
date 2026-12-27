---
title: "X509_NAME_get0_der(3)"
name: "x509_name_get0_der"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_name_get0_der/"
description: "X509_NAME_get0_der – get X509_NAME DER encoding"
---

<p>X509_NAME_get0_der – get X509_NAME DER encoding</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_NAME_get0_der(const X509_NAME *nm, const unsigned char **pder,
                        size_t *pderlen);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>X509_NAME_get0_der()</b> returns an internal pointer to the encoding of an <b>X509_NAME</b> structure in <b>*pder</b> and consisting of <b>*pderlen</b> bytes. It is useful for applications that wish to examine the encoding of an <b>X509_NAME</b> structure without copying it.</p> <h2>RETURN VALUES</h2>
<p>The function <b>X509_NAME_get0_der()</b> returns 1 for success and 0 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
