---
title: "OSSL_IETF_ATTR_SYNTAX_print(3)"
name: "ossl_ietf_attr_syntax_print"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_ietf_attr_syntax_print/"
description: "OSSL_IETF_ATTR_SYNTAX_print – OSSL_IETF_ATTR_SYNTAX printing"
---

<p>OSSL_IETF_ATTR_SYNTAX_print – OSSL_IETF_ATTR_SYNTAX printing</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_acert.h&gt;
 int OSSL_IETF_ATTR_SYNTAX_print(BIO *bp, OSSL_IETF_ATTR_SYNTAX *a,
                                 int indent);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_IETF_ATTR_SYNTAX_print()</b> prints a human readable version of <i>a</i> to BIO <i>bp</i>. Each line of the output is indented by <i>indent</i> spaces.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_IETF_ATTR_SYNTAX_print()</b> return 1 on success or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ASN1_STRING_print_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_IETF_ATTR_SYNTAX_print()</b> was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
