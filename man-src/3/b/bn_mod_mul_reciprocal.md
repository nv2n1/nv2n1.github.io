---
title: "BN_mod_mul_reciprocal(3)"
name: "bn_mod_mul_reciprocal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_mod_mul_reciprocal/"
description: "BN_mod_mul_reciprocal, BN_div_recp, BN_RECP_CTX_new, BN_RECP_CTX_free, BN_RECP_CTX_set – modular multiplication using reciprocal"
---

<p>BN_mod_mul_reciprocal, BN_div_recp, BN_RECP_CTX_new, BN_RECP_CTX_free, BN_RECP_CTX_set – modular multiplication using reciprocal</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 BN_RECP_CTX *BN_RECP_CTX_new(void);
 void BN_RECP_CTX_free(BN_RECP_CTX *recp);
 int BN_RECP_CTX_set(BN_RECP_CTX *recp, const BIGNUM *m, BN_CTX *ctx);
 int BN_div_recp(BIGNUM *dv, BIGNUM *rem, const BIGNUM *a, BN_RECP_CTX *recp,
                 BN_CTX *ctx);
 int BN_mod_mul_reciprocal(BIGNUM *r, const BIGNUM *a, const BIGNUM *b,
                           BN_RECP_CTX *recp, BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_mod_mul_reciprocal()</b> can be used to perform an efficient <b>BN_mod_mul</b>(3) operation when the operation will be performed repeatedly with the same modulus. It computes <b>r</b>=(<b>a</b>*<b>b</b>)%<b>m</b> using <b>recp</b>=1/<b>m</b>, which is set as described below. <b>ctx</b> is a previously allocated <b>BN_CTX</b> used for temporary variables.</p>
<p><b>BN_RECP_CTX_new()</b> allocates and initializes a <b>BN_RECP</b> structure.</p>
<p><b>BN_RECP_CTX_free()</b> frees the components of the <b>BN_RECP</b>, and, if it was created by <b>BN_RECP_CTX_new()</b>, also the structure itself. If <b>recp</b> is NULL, nothing is done.</p>
<p><b>BN_RECP_CTX_set()</b> stores <b>m</b> in <b>recp</b> and sets it up for computing 1/<b>m</b> and shifting it left by BN_num_bits(<b>m</b>)+1 to make it an integer. The result and the number of bits it was shifted left will later be stored in <b>recp</b>.</p>
<p><b>BN_div_recp()</b> divides <b>a</b> by <b>m</b> using <b>recp</b>. It places the quotient in <b>dv</b> and the remainder in <b>rem</b>.</p>
<p>The <b>BN_RECP_CTX</b> structure cannot be shared between threads.</p> <h2>RETURN VALUES</h2>
<p><b>BN_RECP_CTX_new()</b> returns the newly allocated <b>BN_RECP_CTX</b>, and NULL on error.</p>
<p><b>BN_RECP_CTX_free()</b> has no return value.</p>
<p>For the other functions, 1 is returned for success, 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_add</b>(3), <b>BN_CTX_new</b>(3)</p> <h2>HISTORY</h2>
<p><b>BN_RECP_CTX_init()</b> was removed in OpenSSL 1.1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
