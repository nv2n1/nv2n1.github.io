---
title: "BN_secure_new(3)"
name: "bn_secure_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_secure_new/"
description: "BN_new, BN_secure_new, BN_clear, BN_free, BN_clear_free – allocate and free BIGNUMs"
---

<p>BN_new, BN_secure_new, BN_clear, BN_free, BN_clear_free – allocate and free BIGNUMs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 BIGNUM *BN_new(void);
 BIGNUM *BN_secure_new(void);
 void BN_clear(BIGNUM *a);
 void BN_free(BIGNUM *a);
 void BN_clear_free(BIGNUM *a);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_new()</b> allocates and initializes a <b>BIGNUM</b> structure. <b>BN_secure_new()</b> does the same except that the secure heap <b>OPENSSL_secure_malloc</b>(3) is used to store the value.</p>
<p><b>BN_clear()</b> is used to destroy sensitive data such as keys when they are no longer needed. It erases the memory used by <b>a</b> and sets it to the value 0. If <b>a</b> is NULL, nothing is done.</p>
<p><b>BN_free()</b> frees the components of the <b>BIGNUM</b>, and if it was created by <b>BN_new()</b>, also the structure itself. <b>BN_clear_free()</b> additionally overwrites the data before the memory is returned to the system. If <b>a</b> is NULL, nothing is done.</p> <h2>RETURN VALUES</h2>
<p><b>BN_new()</b> and <b>BN_secure_new()</b> return a pointer to the <b>BIGNUM</b> initialised to the value 0. If the allocation fails, they return <b>NULL</b> and set an error code that can be obtained by <b>ERR_get_error</b>(3).</p>
<p><b>BN_clear()</b>, <b>BN_free()</b> and <b>BN_clear_free()</b> have no return values.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>OPENSSL_secure_malloc</b>(3)</p> <h2>HISTORY</h2>
<p><b>BN_init()</b> was removed in OpenSSL 1.1.0; use <b>BN_new()</b> instead.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
