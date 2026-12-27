---
title: "BN_mod_mul_montgomery(3)"
name: "bn_mod_mul_montgomery"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_mod_mul_montgomery/"
description: "BN_mod_mul_montgomery, BN_MONT_CTX_new, BN_MONT_CTX_free, BN_MONT_CTX_set, BN_MONT_CTX_copy, BN_from_montgomery, BN_to_montgomery – Montgomery multiplication"
---

<p>BN_mod_mul_montgomery, BN_MONT_CTX_new, BN_MONT_CTX_free, BN_MONT_CTX_set, BN_MONT_CTX_copy, BN_from_montgomery, BN_to_montgomery – Montgomery multiplication</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 BN_MONT_CTX *BN_MONT_CTX_new(void);
 void BN_MONT_CTX_free(BN_MONT_CTX *mont);
 int BN_MONT_CTX_set(BN_MONT_CTX *mont, const BIGNUM *m, BN_CTX *ctx);
 BN_MONT_CTX *BN_MONT_CTX_copy(BN_MONT_CTX *to, BN_MONT_CTX *from);
 int BN_mod_mul_montgomery(BIGNUM *r, BIGNUM *a, BIGNUM *b,
                           BN_MONT_CTX *mont, BN_CTX *ctx);
 int BN_from_montgomery(BIGNUM *r, BIGNUM *a, BN_MONT_CTX *mont,
                        BN_CTX *ctx);
 int BN_to_montgomery(BIGNUM *r, BIGNUM *a, BN_MONT_CTX *mont,
                      BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement Montgomery multiplication. They are used automatically when <b>BN_mod_exp</b>(3) is called with suitable input, but they may be useful when several operations are to be performed using the same modulus.</p>
<p><b>BN_MONT_CTX_new()</b> allocates and initializes a <b>BN_MONT_CTX</b> structure.</p>
<p><b>BN_MONT_CTX_set()</b> sets up the <i>mont</i> structure from the modulus <i>m</i> by precomputing its inverse and a value R.</p>
<p><b>BN_MONT_CTX_copy()</b> copies the <b>BN_MONT_CTX</b> <i>from</i> to <i>to</i>.</p>
<p><b>BN_MONT_CTX_free()</b> frees the components of the <b>BN_MONT_CTX</b>, and, if it was created by <b>BN_MONT_CTX_new()</b>, also the structure itself. If <b>mont</b> is NULL, nothing is done.</p>
<p><b>BN_mod_mul_montgomery()</b> computes Mont(<i>a</i>,<i>b</i>):=<i>a</i>*<i>b</i>*R^-1 and places the result in <i>r</i>.</p>
<p><b>BN_from_montgomery()</b> performs the Montgomery reduction <i>r</i> = <i>a</i>*R^-1.</p>
<p><b>BN_to_montgomery()</b> computes Mont(<i>a</i>,R^2), i.e. <i>a</i>*R. Note that <i>a</i> must be nonnegative and smaller than the modulus.</p>
<p>For all functions, <i>ctx</i> is a previously allocated <b>BN_CTX</b> used for temporary variables.</p> <h2>RETURN VALUES</h2>
<p><b>BN_MONT_CTX_new()</b> returns the newly allocated <b>BN_MONT_CTX</b>, and NULL on error.</p>
<p><b>BN_MONT_CTX_free()</b> has no return value.</p>
<p>For the other functions, 1 is returned for success, 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>WARNINGS</h2>
<p>The inputs must be reduced modulo <b>m</b>, otherwise the result will be outside the expected range.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_add</b>(3), <b>BN_CTX_new</b>(3)</p> <h2>HISTORY</h2>
<p><b>BN_MONT_CTX_init()</b> was removed in OpenSSL 1.1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
