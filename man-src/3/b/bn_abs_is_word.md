---
title: "BN_abs_is_word(3)"
name: "bn_abs_is_word"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_abs_is_word/"
description: "BN_cmp, BN_ucmp, BN_is_zero, BN_is_one, BN_is_word, BN_abs_is_word, BN_is_odd, BN_are_coprime – BIGNUM comparison and test functions"
---

<p>BN_cmp, BN_ucmp, BN_is_zero, BN_is_one, BN_is_word, BN_abs_is_word, BN_is_odd, BN_are_coprime – BIGNUM comparison and test functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_cmp(const BIGNUM *a, const BIGNUM *b);
 int BN_ucmp(const BIGNUM *a, const BIGNUM *b);
 int BN_is_zero(const BIGNUM *a);
 int BN_is_one(const BIGNUM *a);
 int BN_is_word(const BIGNUM *a, const BN_ULONG w);
 int BN_abs_is_word(const BIGNUM *a, const BN_ULONG w);
 int BN_is_odd(const BIGNUM *a);
 int BN_are_coprime(BIGNUM *a, const BIGNUM *b, BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_cmp()</b> compares the numbers <i>a</i> and <i>b</i>. <b>BN_ucmp()</b> compares their absolute values.</p>
<p><b>BN_is_zero()</b>, <b>BN_is_one()</b>, <b>BN_is_word()</b> and <b>BN_abs_is_word()</b> test if <i>a</i> equals 0, 1, <i>w</i>, or |<i>w</i>| respectively. <b>BN_is_odd()</b> tests if <i>a</i> is odd.</p>
<p><b>BN_are_coprime()</b> determines if <b>a</b> and <b>b</b> are coprime. <b>ctx</b> is used internally for storing temporary variables. The values of <b>a</b> and <b>b</b> and <b>ctx</b> must not be NULL.</p> <h2>RETURN VALUES</h2>
<p><b>BN_cmp()</b> returns -1 if <i>a</i> &lt; <i>b</i>, 0 if <i>a</i> == <i>b</i> and 1 if <i>a</i> &gt; <i>b</i>. <b>BN_ucmp()</b> is the same using the absolute values of <i>a</i> and <i>b</i>.</p>
<p><b>BN_is_zero()</b>, <b>BN_is_one()</b> <b>BN_is_word()</b>, <b>BN_abs_is_word()</b> and <b>BN_is_odd()</b> return 1 if the condition is true, 0 otherwise.</p>
<p><b>BN_are_coprime()</b> returns 1 if the <b>BIGNUM</b>'s are coprime, otherwise it returns 0.</p> <h2>HISTORY</h2>
<p>Prior to OpenSSL 1.1.0, <b>BN_is_zero()</b>, <b>BN_is_one()</b>, <b>BN_is_word()</b>, <b>BN_abs_is_word()</b> and <b>BN_is_odd()</b> were macros.</p>
<p>The function <b>BN_are_coprime()</b> was added in OpenSSL 3.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
