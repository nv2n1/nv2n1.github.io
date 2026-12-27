---
title: "BN_mod_inverse(3)"
name: "bn_mod_inverse"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_mod_inverse/"
description: "BN_mod_inverse – compute inverse modulo n"
---

<p>BN_mod_inverse – compute inverse modulo n</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 BIGNUM *BN_mod_inverse(BIGNUM *r, BIGNUM *a, const BIGNUM *n,
                        BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_mod_inverse()</b> computes the inverse of <b>a</b> modulo <b>n</b> places the result in <b>r</b> (&quot;(a*r)%n==1&quot;). If <b>r</b> is NULL, a new <b>BIGNUM</b> is created.</p>
<p><b>ctx</b> is a previously allocated <b>BN_CTX</b> used for temporary variables. <b>r</b> may be the same <b>BIGNUM</b> as <b>a</b>.</p> <h2>NOTES</h2>
<p>It is an error to use the same <b>BIGNUM</b> as <b>n</b>.</p> <h2>RETURN VALUES</h2>
<p><b>BN_mod_inverse()</b> returns the <b>BIGNUM</b> containing the inverse, and NULL on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_add</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
