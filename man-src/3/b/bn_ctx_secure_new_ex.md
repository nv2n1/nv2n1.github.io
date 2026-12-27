---
title: "BN_CTX_secure_new_ex(3)"
name: "bn_ctx_secure_new_ex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_ctx_secure_new_ex/"
description: "BN_CTX_new_ex, BN_CTX_new, BN_CTX_secure_new_ex, BN_CTX_secure_new, BN_CTX_free – allocate and free BN_CTX structures"
---

<p>BN_CTX_new_ex, BN_CTX_new, BN_CTX_secure_new_ex, BN_CTX_secure_new, BN_CTX_free – allocate and free BN_CTX structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 BN_CTX *BN_CTX_new_ex(OSSL_LIB_CTX *ctx);
 BN_CTX *BN_CTX_new(void);
 BN_CTX *BN_CTX_secure_new_ex(OSSL_LIB_CTX *ctx);
 BN_CTX *BN_CTX_secure_new(void);
 void BN_CTX_free(BN_CTX *c);</code></pre><h2>DESCRIPTION</h2>
<p>A <b>BN_CTX</b> is a structure that holds <b>BIGNUM</b> temporary variables used by library functions. Since dynamic memory allocation to create <b>BIGNUM</b>s is rather expensive when used in conjunction with repeated subroutine calls, the <b>BN_CTX</b> structure is used.</p>
<p><b>BN_CTX_new_ex()</b> allocates and initializes a <b>BN_CTX</b> structure for the given library context <b>ctx</b>. The &lt;ctx&gt; value may be NULL in which case the default library context will be used. <b>BN_CTX_new()</b> is the same as <b>BN_CTX_new_ex()</b> except that the default library context is always used.</p>
<p><b>BN_CTX_secure_new_ex()</b> allocates and initializes a <b>BN_CTX</b> structure but uses the secure heap (see <b>CRYPTO_secure_malloc</b>(3)) to hold the <b>BIGNUM</b>s for the given library context <b>ctx</b>. The &lt;ctx&gt; value may be NULL in which case the default library context will be used. <b>BN_CTX_secure_new()</b> is the same as <b>BN_CTX_secure_new_ex()</b> except that the default library context is always used.</p>
<p><b>BN_CTX_free()</b> frees the components of the <b>BN_CTX</b> and the structure itself. Since <b>BN_CTX_start()</b> is required in order to obtain <b>BIGNUM</b>s from the <b>BN_CTX</b>, in most cases <b>BN_CTX_end()</b> must be called before the <b>BN_CTX</b> may be freed by <b>BN_CTX_free()</b>. If <b>c</b> is NULL, nothing is done.</p>
<p>A given <b>BN_CTX</b> must only be used by a single thread of execution. No locking is performed, and the internal pool allocator will not properly handle multiple threads of execution.</p> <h2>RETURN VALUES</h2>
<p><b>BN_CTX_new()</b> and <b>BN_CTX_secure_new()</b> return a pointer to the <b>BN_CTX</b>. If the allocation fails, they return <b>NULL</b> and sets an error code that can be obtained by <b>ERR_get_error</b>(3).</p>
<p><b>BN_CTX_free()</b> has no return values.</p> <h2>REMOVED FUNCTIONALITY</h2>
<pre> void BN_CTX_init(BN_CTX *c);
</pre>
<p><b>BN_CTX_init()</b> is no longer available as of OpenSSL 1.1.0. Applications should replace use of BN_CTX_init with BN_CTX_new instead:</p>

<pre> BN_CTX *ctx;
 ctx = BN_CTX_new();
 if (!ctx)
     /* error */
 ...
 BN_CTX_free(ctx);
</pre> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_add</b>(3), <b>BN_CTX_start</b>(3)</p> <h2>HISTORY</h2>
<p><b>BN_CTX_init()</b> was removed in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
