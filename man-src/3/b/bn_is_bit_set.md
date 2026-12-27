---
title: "BN_is_bit_set(3)"
name: "bn_is_bit_set"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_is_bit_set/"
description: "BN_set_bit, BN_clear_bit, BN_is_bit_set, BN_mask_bits, BN_lshift, BN_lshift1, BN_rshift, BN_rshift1 – bit operations on BIGNUMs"
---

<p>BN_set_bit, BN_clear_bit, BN_is_bit_set, BN_mask_bits, BN_lshift, BN_lshift1, BN_rshift, BN_rshift1 – bit operations on BIGNUMs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_set_bit(BIGNUM *a, int n);
 int BN_clear_bit(BIGNUM *a, int n);
 int BN_is_bit_set(const BIGNUM *a, int n);
 int BN_mask_bits(BIGNUM *a, int n);
 int BN_lshift(BIGNUM *r, const BIGNUM *a, int n);
 int BN_lshift1(BIGNUM *r, BIGNUM *a);
 int BN_rshift(BIGNUM *r, BIGNUM *a, int n);
 int BN_rshift1(BIGNUM *r, BIGNUM *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_set_bit()</b> sets bit <b>n</b> in <b>a</b> to 1 (&quot;a|=(1&lt;&lt;n)&quot;). The number is expanded if necessary.</p>
<p><b>BN_clear_bit()</b> sets bit <b>n</b> in <b>a</b> to 0 (&quot;a&amp;=~(1&lt;&lt;n)&quot;). An error occurs if <b>a</b> is shorter than <b>n</b> bits.</p>
<p><b>BN_is_bit_set()</b> tests if bit <b>n</b> in <b>a</b> is set.</p>
<p><b>BN_mask_bits()</b> truncates <b>a</b> to an <b>n</b> bit number (&quot;a&amp;=~((~0)&lt;&lt;n)&quot;). An error occurs if <b>n</b> is negative. An error is also returned if the internal representation of <b>a</b> is already shorter than <b>n</b> bits. The internal representation depends on the platform's word size, and this error can be safely ignored. Use <b>BN_num_bits</b>(3) to determine the exact number of bits if needed.</p>
<p><b>BN_lshift()</b> shifts <b>a</b> left by <b>n</b> bits and places the result in <b>r</b> (&quot;r=a*2^n&quot;). Note that <b>n</b> must be nonnegative. <b>BN_lshift1()</b> shifts <b>a</b> left by one and places the result in <b>r</b> (&quot;r=2*a&quot;).</p>
<p><b>BN_rshift()</b> shifts <b>a</b> right by <b>n</b> bits and places the result in <b>r</b> (&quot;r=a/2^n&quot;). Note that <b>n</b> must be nonnegative. <b>BN_rshift1()</b> shifts <b>a</b> right by one and places the result in <b>r</b> (&quot;r=a/2&quot;).</p>
<p>For the shift functions, <b>r</b> and <b>a</b> may be the same variable.</p> <h2>RETURN VALUES</h2>
<p><b>BN_is_bit_set()</b> returns 1 if the bit is set, 0 otherwise.</p>
<p>All other functions return 1 for success, 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>BN_num_bytes</b>(3), <b>BN_add</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
