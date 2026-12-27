---
title: "BN_mod_word(3)"
name: "bn_mod_word"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_mod_word/"
description: "BN_add_word, BN_sub_word, BN_mul_word, BN_div_word, BN_mod_word – arithmetic functions on BIGNUMs with integers"
---

<p>BN_add_word, BN_sub_word, BN_mul_word, BN_div_word, BN_mod_word – arithmetic functions on BIGNUMs with integers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_add_word(BIGNUM *a, BN_ULONG w);
 int BN_sub_word(BIGNUM *a, BN_ULONG w);
 int BN_mul_word(BIGNUM *a, BN_ULONG w);
 BN_ULONG BN_div_word(BIGNUM *a, BN_ULONG w);
 BN_ULONG BN_mod_word(const BIGNUM *a, BN_ULONG w);</code></pre><h2>DESCRIPTION</h2>
<p>These functions perform arithmetic operations on BIGNUMs with unsigned integers. They are much more efficient than the normal BIGNUM arithmetic operations.</p>
<p><b>BN_add_word()</b> adds <b>w</b> to <b>a</b> (&quot;a+=w&quot;).</p>
<p><b>BN_sub_word()</b> subtracts <b>w</b> from <b>a</b> (&quot;a-=w&quot;).</p>
<p><b>BN_mul_word()</b> multiplies <b>a</b> and <b>w</b> (&quot;a*=w&quot;).</p>
<p><b>BN_div_word()</b> divides <b>a</b> by <b>w</b> (&quot;a/=w&quot;) and returns the remainder.</p>
<p><b>BN_mod_word()</b> returns the remainder of <b>a</b> divided by <b>w</b> (&quot;a%w&quot;).</p>
<p>For <b>BN_div_word()</b> and <b>BN_mod_word()</b>, <b>w</b> must not be 0.</p> <h2>RETURN VALUES</h2>
<p><b>BN_add_word()</b>, <b>BN_sub_word()</b> and <b>BN_mul_word()</b> return 1 for success, 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p>
<p><b>BN_mod_word()</b> and <b>BN_div_word()</b> return <b>a</b>%<b>w</b> on success and <b>(BN_ULONG)-1</b> if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_add</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
