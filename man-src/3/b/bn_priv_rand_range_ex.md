---
title: "BN_priv_rand_range_ex(3)"
name: "bn_priv_rand_range_ex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_priv_rand_range_ex/"
description: "BN_rand_ex, BN_rand, BN_priv_rand_ex, BN_priv_rand, BN_pseudo_rand, BN_rand_range_ex, BN_rand_range, BN_priv_rand_range_ex, BN_priv_rand_range, BN_pseudo_rand_range – generate pseudo-random number"
---

<p>BN_rand_ex, BN_rand, BN_priv_rand_ex, BN_priv_rand, BN_pseudo_rand, BN_rand_range_ex, BN_rand_range, BN_priv_rand_range_ex, BN_priv_rand_range, BN_pseudo_rand_range – generate pseudo-random number</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_rand_ex(BIGNUM *rnd, int bits, int top, int bottom,
                unsigned int strength, BN_CTX *ctx);
 int BN_rand(BIGNUM *rnd, int bits, int top, int bottom);
 int BN_priv_rand_ex(BIGNUM *rnd, int bits, int top, int bottom,
                     unsigned int strength, BN_CTX *ctx);
 int BN_priv_rand(BIGNUM *rnd, int bits, int top, int bottom);
 int BN_rand_range_ex(BIGNUM *rnd, const BIGNUM *range, unsigned int strength,
                      BN_CTX *ctx);
 int BN_rand_range(BIGNUM *rnd, const BIGNUM *range);
 int BN_priv_rand_range_ex(BIGNUM *rnd, const BIGNUM *range, unsigned int strength,
                           BN_CTX *ctx);
 int BN_priv_rand_range(BIGNUM *rnd, const BIGNUM *range);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int BN_pseudo_rand(BIGNUM *rnd, int bits, int top, int bottom);
 int BN_pseudo_rand_range(BIGNUM *rnd, const BIGNUM *range);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_rand_ex()</b> generates a cryptographically strong pseudo-random number of <i>bits</i> in length and security strength at least <i>strength</i> bits using the random number generator for the library context associated with <i>ctx</i>. The function stores the generated data in <i>rnd</i>. The parameter <i>ctx</i> may be NULL in which case the default library context is used. If <i>bits</i> is less than zero, or too small to accommodate the requirements specified by the <i>top</i> and <i>bottom</i> parameters, an error is returned. The <i>top</i> parameters specifies requirements on the most significant bit of the generated number. If it is <b>BN_RAND_TOP_ANY</b>, there is no constraint. If it is <b>BN_RAND_TOP_ONE</b>, the top bit must be one. If it is <b>BN_RAND_TOP_TWO</b>, the two most significant bits of the number will be set to 1, so that the product of two such random numbers will always have 2*<i>bits</i> length. If <i>bottom</i> is <b>BN_RAND_BOTTOM_ODD</b>, the number will be odd; if it is <b>BN_RAND_BOTTOM_ANY</b> it can be odd or even. If <i>bits</i> is 1 then <i>top</i> cannot also be <b>BN_RAND_TOP_TWO</b>.</p>
<p><b>BN_rand()</b> is the same as <b>BN_rand_ex()</b> except that the default library context is always used.</p>
<p><b>BN_rand_range_ex()</b> generates a cryptographically strong pseudo-random number <i>rnd</i>, of security strength at least <i>strength</i> bits, in the range 0 &lt;= <i>rnd</i> &lt; <i>range</i> using the random number generator for the library context associated with <i>ctx</i>. The parameter <i>ctx</i> may be NULL in which case the default library context is used.</p>
<p><b>BN_rand_range()</b> is the same as <b>BN_rand_range_ex()</b> except that the default library context is always used.</p>
<p><b>BN_priv_rand_ex()</b>, <b>BN_priv_rand()</b>, <b>BN_priv_rand_rand_ex()</b> and <b>BN_priv_rand_range()</b> have the same semantics as <b>BN_rand_ex()</b>, <b>BN_rand()</b>, <b>BN_rand_range_ex()</b> and <b>BN_rand_range()</b> respectively. They are intended to be used for generating values that should remain private, and mirror the same difference between <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3) and <b>RAND_priv_bytes</b>(3).</p> <h2>NOTES</h2>
<p>Always check the error return value of these functions and do not take randomness for granted: an error occurs if the CSPRNG has not been seeded with enough randomness to ensure an unpredictable byte sequence.</p> <h2>RETURN VALUES</h2>
<p>The functions return 1 on success, 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_add/">RAND_add</a></b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RAND_priv_bytes</b>(3), <b>RAND</b>(7), <b>EVP_RAND</b>(7)</p> <h2>HISTORY</h2>
<ul> <li>Starting with OpenSSL release 1.1.0, <b>BN_pseudo_rand()</b> has been identical to <b>BN_rand()</b> and <b>BN_pseudo_rand_range()</b> has been identical to <b>BN_rand_range()</b>. The <b>BN_pseudo_rand()</b> and <b>BN_pseudo_rand_range()</b> functions were deprecated in OpenSSL 3.0.</li> <li>The <b>BN_priv_rand()</b> and <b>BN_priv_rand_range()</b> functions were added in OpenSSL 1.1.1.</li> <li>The <b>BN_rand_ex()</b>, <b>BN_priv_rand_ex()</b>, <b>BN_rand_range_ex()</b> and <b>BN_priv_rand_range_ex()</b> functions were added in OpenSSL 3.0.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
