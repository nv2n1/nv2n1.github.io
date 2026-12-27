---
title: "BN_mod_exp_mont_consttime_x2(3)"
name: "bn_mod_exp_mont_consttime_x2"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_mod_exp_mont_consttime_x2/"
description: "BN_mod_exp_mont, BN_mod_exp_mont_consttime, BN_mod_exp_mont_consttime_x2 – Montgomery exponentiation"
---

<p>BN_mod_exp_mont, BN_mod_exp_mont_consttime, BN_mod_exp_mont_consttime_x2 – Montgomery exponentiation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_mod_exp_mont(BIGNUM *rr, const BIGNUM *a, const BIGNUM *p,
                     const BIGNUM *m, BN_CTX *ctx, BN_MONT_CTX *in_mont);
 int BN_mod_exp_mont_consttime(BIGNUM *rr, const BIGNUM *a, const BIGNUM *p,
                               const BIGNUM *m, BN_CTX *ctx,
                               BN_MONT_CTX *in_mont);
 int BN_mod_exp_mont_consttime_x2(BIGNUM *rr1, const BIGNUM *a1,
                                  const BIGNUM *p1, const BIGNUM *m1,
                                  BN_MONT_CTX *in_mont1, BIGNUM *rr2,
                                  const BIGNUM *a2, const BIGNUM *p2,
                                  const BIGNUM *m2, BN_MONT_CTX *in_mont2,
                                  BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_mod_exp_mont()</b> computes <i>a</i> to the <i>p</i>-th power modulo <i>m</i> (&quot;rr=a^p % m&quot;) using Montgomery multiplication. <i>in_mont</i> is a Montgomery context and can be NULL. In the case <i>in_mont</i> is NULL, it will be initialized within the function, so you can save time on initialization if you provide it in advance.</p>
<p><b>BN_mod_exp_mont_consttime()</b> computes <i>a</i> to the <i>p</i>-th power modulo <i>m</i> (&quot;rr=a^p % m&quot;) using Montgomery multiplication. It is a variant of <b>BN_mod_exp_mont</b>(3) that uses fixed windows and the special precomputation memory layout to limit data-dependency to a minimum to protect secret exponents. It is called automatically when <b>BN_mod_exp_mont</b>(3) is called with parameters <i>a</i>, <i>p</i>, <i>m</i>, any of which have <b>BN_FLG_CONSTTIME</b> flag.</p>
<p><b>BN_mod_exp_mont_consttime_x2()</b> computes two independent exponentiations <i>a1</i> to the <i>p1</i>-th power modulo <i>m1</i> (&quot;rr1=a1^p1 % m1&quot;) and <i>a2</i> to the <i>p2</i>-th power modulo <i>m2</i> (&quot;rr2=a2^p2 % m2&quot;) using Montgomery multiplication. For some fixed and equal modulus sizes <i>m1</i> and <i>m2</i> it uses optimizations that allow to speedup two exponentiations. In all other cases the function reduces to two calls of <b>BN_mod_exp_mont_consttime</b>(3).</p> <h2>RETURN VALUES</h2>
<p>For all functions 1 is returned for success, 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_mod_exp_mont</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
