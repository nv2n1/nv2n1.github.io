---
title: "X509V3_EXT_print_fp(3)"
name: "x509v3_ext_print_fp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509v3_ext_print_fp/"
description: "X509V3_EXT_print, X509V3_EXT_print_fp – pretty print X509 certificate extensions"
---

<p>X509V3_EXT_print, X509V3_EXT_print_fp – pretty print X509 certificate extensions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int X509V3_EXT_print(BIO *out, const X509_EXTENSION *ext, unsigned long flag, int indent);
 int X509V3_EXT_print_fp(FILE *out, const X509_EXTENSION *ext, int flag, int indent);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509V3_EXT_print()</b> and <b>X509V3_EXT_print_fp()</b> parse and print the extension info from <i>ext</i> to <i>bio</i> or <i>out</i> with indentation set via <i>indent</i>. <i>flag</i> determines the behaviour if an extension could not be parsed and can be one of: <b>X509V3_EXT_DEFAULT</b> (equivalent to 0): an unknown or unparsable extension stops the parsing and the function returns a failure. <b>X509V3_EXT_PARSE_UNKNOWN</b>: an unknown or unparsable extension is handled by printing it through the <b>ASN1_parse_dump()</b> function, and the function returns success. <b>X509V3_EXT_DUMP_UNKNOWN</b>: an unknown or unparsable extension is handled by printing it through the <b>BIO_dump_indent()</b> function, and the function returns success, <b>X509V3_EXT_ERROR_UNKNOWN</b>: an unknown or unparsable extension is handled by printing either &quot;&lt;Not Supported&gt;&quot; or &quot;&lt;Parse Error&gt;&quot;, and the function returns success.</p> <h2>RETURN VALUES</h2>
<p><b>X509V3_EXT_print()</b> and <b>X509V3_EXT_print_fp()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>BIO_dump_indent</b>(3), <b>ASN1_parse_dump</b>(3),</p> <h2>COPYRIGHT</h2>
<p>Copyright 2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
