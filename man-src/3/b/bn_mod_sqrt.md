---
title: "BN_mod_sqrt(3)"
name: "bn_mod_sqrt"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_mod_sqrt/"
description: "BN_add, BN_sub, BN_mul, BN_sqr, BN_div, BN_mod, BN_nnmod, BN_mod_add, BN_mod_sub, BN_mod_mul, BN_mod_sqr, BN_mod_sqrt, BN_exp, BN_mod_exp, BN_gcd – arithmetic operations on BIGNUMs"
---

<p>BN_add, BN_sub, BN_mul, BN_sqr, BN_div, BN_mod, BN_nnmod, BN_mod_add, BN_mod_sub, BN_mod_mul, BN_mod_sqr, BN_mod_sqrt, BN_exp, BN_mod_exp, BN_gcd – arithmetic operations on BIGNUMs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_add(BIGNUM *r, const BIGNUM *a, const BIGNUM *b);
 int BN_sub(BIGNUM *r, const BIGNUM *a, const BIGNUM *b);
 int BN_mul(BIGNUM *r, const BIGNUM *a, const BIGNUM *b, BN_CTX *ctx);
 int BN_sqr(BIGNUM *r, const BIGNUM *a, BN_CTX *ctx);
 int BN_div(BIGNUM *dv, BIGNUM *rem, const BIGNUM *a, const BIGNUM *d,
            BN_CTX *ctx);
 int BN_mod(BIGNUM *rem, const BIGNUM *a, const BIGNUM *m, BN_CTX *ctx);
 int BN_nnmod(BIGNUM *r, const BIGNUM *a, const BIGNUM *m, BN_CTX *ctx);
 int BN_mod_add(BIGNUM *r, const BIGNUM *a, const BIGNUM *b, const BIGNUM *m,
                BN_CTX *ctx);
 int BN_mod_sub(BIGNUM *r, const BIGNUM *a, const BIGNUM *b, const BIGNUM *m,
                BN_CTX *ctx);
 int BN_mod_mul(BIGNUM *r, const BIGNUM *a, const BIGNUM *b, const BIGNUM *m,
                BN_CTX *ctx);
 int BN_mod_sqr(BIGNUM *r, const BIGNUM *a, const BIGNUM *m, BN_CTX *ctx);
 BIGNUM *BN_mod_sqrt(BIGNUM *in, const BIGNUM *a, const BIGNUM *p, BN_CTX *ctx);
 int BN_exp(BIGNUM *r, const BIGNUM *a, const BIGNUM *p, BN_CTX *ctx);
 int BN_mod_exp(BIGNUM *r, const BIGNUM *a, const BIGNUM *p,
                const BIGNUM *m, BN_CTX *ctx);
 int BN_gcd(BIGNUM *r, const BIGNUM *a, const BIGNUM *b, BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_add()</b> adds <i>a</i> and <i>b</i> and places the result in <i>r</i> (&quot;r=a+b&quot;). <i>r</i> may be the same <b>BIGNUM</b> as <i>a</i> or <i>b</i>.</p>
<p><b>BN_sub()</b> subtracts <i>b</i> from <i>a</i> and places the result in <i>r</i> (&quot;r=a-b&quot;). <i>r</i> may be the same <b>BIGNUM</b> as <i>a</i> or <i>b</i>.</p>
<p><b>BN_mul()</b> multiplies <i>a</i> and <i>b</i> and places the result in <i>r</i> (&quot;r=a*b&quot;). <i>r</i> may be the same <b>BIGNUM</b> as <i>a</i> or <i>b</i>. For multiplication by powers of 2, use <b>BN_lshift</b>(3).</p>
<p><b>BN_sqr()</b> takes the square of <i>a</i> and places the result in <i>r</i> (&quot;r=a^2&quot;). <i>r</i> and <i>a</i> may be the same <b>BIGNUM</b>. This function is faster than BN_mul(r,a,a).</p>
<p><b>BN_div()</b> divides <i>a</i> by <i>d</i> and places the result in <i>dv</i> and the remainder in <i>rem</i> (&quot;dv=a/d, rem=a%d&quot;). Either of <i>dv</i> and <i>rem</i> may be <b>NULL</b>, in which case the respective value is not returned. The result is rounded towards zero; thus if <i>a</i> is negative, the remainder will be zero or negative. For division by powers of 2, use <b>BN_rshift</b>(3).</p>
<p><b>BN_mod()</b> corresponds to <b>BN_div()</b> with <i>dv</i> set to <b>NULL</b>.</p>
<p><b>BN_nnmod()</b> reduces <i>a</i> modulo <i>m</i> and places the nonnegative remainder in <i>r</i>.</p>
<p><b>BN_mod_add()</b> adds <i>a</i> to <i>b</i> modulo <i>m</i> and places the nonnegative result in <i>r</i>.</p>
<p><b>BN_mod_sub()</b> subtracts <i>b</i> from <i>a</i> modulo <i>m</i> and places the nonnegative result in <i>r</i>.</p>
<p><b>BN_mod_mul()</b> multiplies <i>a</i> by <i>b</i> and finds the nonnegative remainder respective to modulus <i>m</i> (&quot;r=(a*b) mod m&quot;). <i>r</i> may be the same <b>BIGNUM</b> as <i>a</i> or <i>b</i>. For more efficient algorithms for repeated computations using the same modulus, see <b>BN_mod_mul_montgomery</b>(3) and <b>BN_mod_mul_reciprocal</b>(3).</p>
<p><b>BN_mod_sqr()</b> takes the square of <i>a</i> modulo <b>m</b> and places the result in <i>r</i>.</p>
<p><b>BN_mod_sqrt()</b> returns the modular square root of <i>a</i> such that &quot;in^2 = a (mod p)&quot;. The modulus <i>p</i> must be a prime, otherwise an error or an incorrect &quot;result&quot; will be returned. The result is stored into <i>in</i> which can be NULL. The result will be newly allocated in that case.</p>
<p><b>BN_exp()</b> raises <i>a</i> to the <i>p</i>-th power and places the result in <i>r</i> (&quot;r=a^p&quot;). This function is faster than repeated applications of <b>BN_mul()</b>.</p>
<p><b>BN_mod_exp()</b> computes <i>a</i> to the <i>p</i>-th power modulo <i>m</i> (&quot;r=a^p % m&quot;). This function uses less time and space than <b>BN_exp()</b>. Do not call this function when <b>m</b> is even and any of the parameters have the <b>BN_FLG_CONSTTIME</b> flag set.</p>
<p><b>BN_gcd()</b> computes the greatest common divisor of <i>a</i> and <i>b</i> and places the result in <i>r</i>. <i>r</i> may be the same <b>BIGNUM</b> as <i>a</i> or <i>b</i>.</p>
<p>For all functions that take a <i>ctx</i> parameter, it must be a previously allocated <b>BN_CTX</b> used for temporary variables; see <b>BN_CTX_new</b>(3). Unless stated otherwise in the documentation for a specific function, the <i>ctx</i> parameter must not be NULL.</p>
<p>Unless noted otherwise, the result <b>BIGNUM</b> must be different from the arguments.</p> <h2>NOTES</h2>
<p>For modular operations such as <b>BN_nnmod()</b> or <b>BN_mod_exp()</b> it is an error to use the same <b>BIGNUM</b> object for the modulus as for the output.</p> <h2>RETURN VALUES</h2>
<p>The <b>BN_mod_sqrt()</b> returns the result (possibly incorrect if <i>p</i> is not a prime), or NULL.</p>
<p>For all remaining functions, 1 is returned for success, 0 on error. The return value should always be checked (e.g., &quot;if (!BN_add(r,a,b)) goto err;&quot;). The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_CTX_new</b>(3), <b>BN_add_word</b>(3), <b>BN_set_bit</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
