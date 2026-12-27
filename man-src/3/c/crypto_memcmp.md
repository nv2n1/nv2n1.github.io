---
title: "CRYPTO_memcmp(3)"
name: "crypto_memcmp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypto_memcmp/"
description: "CRYPTO_memcmp – Constant time memory comparison"
---

<p>CRYPTO_memcmp – Constant time memory comparison</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 int CRYPTO_memcmp(const void *a, const void *b, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>The CRYPTO_memcmp function compares the <b>len</b> bytes pointed to by <b>a</b> and <b>b</b> for equality. It takes an amount of time dependent on <b>len</b>, but independent of the contents of the memory regions pointed to by <b>a</b> and <b>b</b>.</p> <h2>RETURN VALUES</h2>
<p><b>CRYPTO_memcmp()</b> returns 0 if the memory regions are equal and nonzero otherwise.</p> <h2>NOTES</h2>
<p>Unlike <b>memcmp</b>(2), this function cannot be used to order the two memory regions as the return value when they differ is undefined, other than being nonzero.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
