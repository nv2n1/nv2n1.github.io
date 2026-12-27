---
title: "OSSL_GENERAL_NAMES_print(3)"
name: "ossl_general_names_print"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_general_names_print/"
description: "OSSL_GENERAL_NAMES_print – print GeneralNames in a human-friendly, multi-line string"
---

<p>OSSL_GENERAL_NAMES_print – print GeneralNames in a human-friendly, multi-line string</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int OSSL_GENERAL_NAMES_print(BIO *out, GENERAL_NAMES *gens, int indent);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_GENERAL_NAMES_print()</b> prints a human readable version of the GeneralNames <i>gens</i> to BIO <i>out</i>. Each line is indented by <i>indent</i> spaces.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_GENERAL_NAMES_print()</b> always returns 1.</p> <h2>HISTORY</h2>
<p>The functions described here were all added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
