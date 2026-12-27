---
title: "BN_swap(3)"
name: "bn_swap"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_swap/"
description: "BN_swap – exchange BIGNUMs"
---

<p>BN_swap – exchange BIGNUMs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 void BN_swap(BIGNUM *a, BIGNUM *b);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_swap()</b> exchanges the values of <i>a</i> and <i>b</i>.</p> <h2>RETURN VALUES</h2>
<p><b>BN_swap()</b> does not return a value.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
