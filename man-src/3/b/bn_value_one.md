---
title: "BN_value_one(3)"
name: "bn_value_one"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_value_one/"
description: "BN_zero, BN_one, BN_value_one, BN_set_word, BN_get_word – BIGNUM assignment operations"
---

<p>BN_zero, BN_one, BN_value_one, BN_set_word, BN_get_word – BIGNUM assignment operations</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 void BN_zero(BIGNUM *a);
 int BN_one(BIGNUM *a);
 const BIGNUM *BN_value_one(void);
 int BN_set_word(BIGNUM *a, BN_ULONG w);
 unsigned BN_ULONG BN_get_word(BIGNUM *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_ULONG</b> is a macro that will be an unsigned integral type optimized for the most efficient implementation on the local platform.</p>
<p><b>BN_zero()</b>, <b>BN_one()</b> and <b>BN_set_word()</b> set <b>a</b> to the values 0, 1 and <b>w</b> respectively. <b>BN_zero()</b> and <b>BN_one()</b> are macros.</p>
<p><b>BN_value_one()</b> returns a <b>BIGNUM</b> constant of value 1. This constant is useful for use in comparisons and assignment.</p>
<p><b>BN_get_word()</b> returns <b>a</b>, if it can be represented as a <b>BN_ULONG</b>.</p> <h2>RETURN VALUES</h2>
<p><b>BN_get_word()</b> returns the value <b>a</b>, or all-bits-set if <b>a</b> cannot be represented as a single integer.</p>
<p><b>BN_one()</b> and <b>BN_set_word()</b> return 1 on success, 0 otherwise. <b>BN_value_one()</b> returns the constant. <b>BN_zero()</b> never fails and returns no value.</p> <h2>BUGS</h2>
<p>If a <b>BIGNUM</b> is equal to the value of all-bits-set, it will collide with the error condition returned by <b>BN_get_word()</b> which uses that as an error value.</p>
<p><b>BN_ULONG</b> should probably be a typedef.</p> <h2>SEE ALSO</h2>
<p><b>BN_bn2bin</b>(3)</p> <h2>HISTORY</h2>
<p>In OpenSSL 0.9.8, <b>BN_zero()</b> was changed to not return a value; previous versions returned an int.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
