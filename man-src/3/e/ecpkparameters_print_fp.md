---
title: "ECPKParameters_print_fp(3)"
name: "ecpkparameters_print_fp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ecpkparameters_print_fp/"
description: "ECPKParameters_print, ECPKParameters_print_fp – Functions for decoding and encoding ASN1 representations of elliptic curve entities"
---

<p>ECPKParameters_print, ECPKParameters_print_fp – Functions for decoding and encoding ASN1 representations of elliptic curve entities</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ec.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int ECPKParameters_print(BIO *bp, const EC_GROUP *x, int off);
 int ECPKParameters_print_fp(FILE *fp, const EC_GROUP *x, int off);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_print_params</b>(3)</p>
<p>The ECPKParameters represent the public parameters for an <b>EC_GROUP</b> structure, which represents a curve.</p>
<p>The <b>ECPKParameters_print()</b> and <b>ECPKParameters_print_fp()</b> functions print a human-readable output of the public parameters of the EC_GROUP to <b>bp</b> or <b>fp</b>. The output lines are indented by <b>off</b> spaces.</p> <h2>RETURN VALUES</h2>
<p><b>ECPKParameters_print()</b> and <b>ECPKParameters_print_fp()</b> return 1 for success and 0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>EC_GROUP_new</b>(3), <b>EC_GROUP_copy</b>(3), <b>EC_POINT_new</b>(3), <b>EC_POINT_add</b>(3), <b>EC_KEY_new</b>(3), <b>EC_GFp_simple_method</b>(3),</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
