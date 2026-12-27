---
title: "OSSL_PARAM_print_to_bio(3)"
name: "ossl_param_print_to_bio"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_param_print_to_bio/"
description: "OSSL_PARAM_print_to_bio – OSSL_PARAM interrogation utilities"
---

<p>OSSL_PARAM_print_to_bio – OSSL_PARAM interrogation utilities</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/params.h&gt;
 int OSSL_PARAM_print_to_bio(const OSSL_PARAM *p, BIO *bio,
                             int print_values);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_PARAM_print_to_bio()</b> formats each parameter contained in the passed in array of <b>OSSL_PARAM</b> values <i>p</i>, and prints both the key, and optionally its value, to a provided <b>BIO</b>. <i>p</i> must be a non-null array of OSSL_PARAM values, terminated with a value containing a null <i>key</i> member. <i>print_values</i> is a control parameter, indicating that key values should be printed, in addition to key names.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_PARAM_print_to_bio()</b> returns 1 on success, and 0 on failure</p> <h2>HISTORY</h2>
<p><b>OSSL_PARAM_print_to_bio()</b> was added in OpenSSL 3.5</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
