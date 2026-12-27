---
title: "BUF_MEM_grow_clean(3)"
name: "buf_mem_grow_clean"
section: "3"
letter: "b"
url: "/docs/linux/man/3-buf_mem_grow_clean/"
description: "BUF_MEM_new, BUF_MEM_new_ex, BUF_MEM_free, BUF_MEM_grow, BUF_MEM_grow_clean, BUF_reverse – simple character array structure"
---

<p>BUF_MEM_new, BUF_MEM_new_ex, BUF_MEM_free, BUF_MEM_grow, BUF_MEM_grow_clean, BUF_reverse – simple character array structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/buffer.h&gt;
 BUF_MEM *BUF_MEM_new(void);
 BUF_MEM *BUF_MEM_new_ex(unsigned long flags);
 void BUF_MEM_free(BUF_MEM *a);
 int BUF_MEM_grow(BUF_MEM *str, int len);
 size_t BUF_MEM_grow_clean(BUF_MEM *str, size_t len);
 void BUF_reverse(unsigned char *out, const unsigned char *in, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The buffer library handles simple character arrays. Buffers are used for various purposes in the library, most notably memory BIOs.</p>
<p><b>BUF_MEM_new()</b> allocates a new buffer of zero size.</p>
<p><b>BUF_MEM_new_ex()</b> allocates a buffer with the specified flags. The flag <b>BUF_MEM_FLAG_SECURE</b> specifies that the <b>data</b> pointer should be allocated on the secure heap; see <b>CRYPTO_secure_malloc</b>(3).</p>
<p><b>BUF_MEM_free()</b> frees up an already existing buffer. The data is zeroed before freeing up in case the buffer contains sensitive data. If the argument is NULL, nothing is done.</p>
<p><b>BUF_MEM_grow()</b> changes the size of an already existing buffer to <b>len</b>. Any data already in the buffer is preserved if it increases in size.</p>
<p><b>BUF_MEM_grow_clean()</b> is similar to <b>BUF_MEM_grow()</b> but it sets any free'd or additionally-allocated memory to zero.</p>
<p><b>BUF_reverse()</b> reverses <b>size</b> bytes at <b>in</b> into <b>out</b>. If <b>in</b> is NULL, the array is reversed in-place.</p> <h2>RETURN VALUES</h2>
<p><b>BUF_MEM_new()</b> returns the buffer or NULL on error.</p>
<p><b>BUF_MEM_free()</b> has no return value.</p>
<p><b>BUF_MEM_grow()</b> and <b>BUF_MEM_grow_clean()</b> return zero on error or the new size (i.e., <b>len</b>).</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7), <b>CRYPTO_secure_malloc</b>(3).</p> <h2>HISTORY</h2>
<p>The <b>BUF_MEM_new_ex()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
