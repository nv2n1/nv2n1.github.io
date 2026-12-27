---
title: "BN_CTX_start(3)"
name: "bn_ctx_start"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_ctx_start/"
description: "BN_CTX_start, BN_CTX_get, BN_CTX_end – use temporary BIGNUM variables"
---

<p>BN_CTX_start, BN_CTX_get, BN_CTX_end – use temporary BIGNUM variables</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 void BN_CTX_start(BN_CTX *ctx);
 BIGNUM *BN_CTX_get(BN_CTX *ctx);
 void BN_CTX_end(BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to obtain temporary <b>BIGNUM</b> variables from a <b>BN_CTX</b> (which can been created by using <b>BN_CTX_new</b>(3)) in order to save the overhead of repeatedly creating and freeing <b>BIGNUM</b>s in functions that are called from inside a loop.</p>
<p>A function must call <b>BN_CTX_start()</b> first. Then, <b>BN_CTX_get()</b> may be called repeatedly to obtain temporary <b>BIGNUM</b>s. All <b>BN_CTX_get()</b> calls must be made before calling any other functions that use the <b>ctx</b> as an argument.</p>
<p>Finally, <b>BN_CTX_end()</b> must be called before returning from the function. If <b>ctx</b> is NULL, nothing is done. When <b>BN_CTX_end()</b> is called, the <b>BIGNUM</b> pointers obtained from <b>BN_CTX_get()</b> become invalid.</p> <h2>RETURN VALUES</h2>
<p><b>BN_CTX_start()</b> and <b>BN_CTX_end()</b> return no values.</p>
<p><b>BN_CTX_get()</b> returns a pointer to the <b>BIGNUM</b>, or <b>NULL</b> on error. Once <b>BN_CTX_get()</b> has failed, the subsequent calls will return <b>NULL</b> as well, so it is sufficient to check the return value of the last <b>BN_CTX_get()</b> call. In case of an error, an error code is set, which can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>BN_CTX_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
