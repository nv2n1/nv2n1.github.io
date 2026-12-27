---
title: "PBMAC1_get1_pbkdf2_param(3)"
name: "pbmac1_get1_pbkdf2_param"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pbmac1_get1_pbkdf2_param/"
description: "PBMAC1_get1_pbkdf2_param – Function to manipulate a PBMAC1 MAC structure"
---

<p>PBMAC1_get1_pbkdf2_param – Function to manipulate a PBMAC1 MAC structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 PBKDF2PARAM *PBMAC1_get1_pbkdf2_param(const X509_ALGOR *macalg);</code></pre><h2>DESCRIPTION</h2>
<p><b>PBMAC1_get1_pbkdf2_param()</b> retrieves a <b>PBKDF2PARAM</b> structure from an <i>X509_ALGOR</i> structure.</p> <h2>RETURN VALUES</h2>
<p><b>PBMAC1_get1_pbkdf2_param()</b> returns NULL in case when PBMAC1 uses an algorithm apart from <b>PBKDF2</b> or when passed incorrect parameters and a pointer to <b>PBKDF2PARAM</b> structure otherwise.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 9579 (&lt;https://tools.ietf.org/html/rfc9579&gt;)</p> <h2>SEE ALSO</h2>
<p><b>openssl-pkcs12</b>(1)</p> <h2>HISTORY</h2>
<p>The <i>PBMAC1_get1_pbkdf2_param</i> function was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
