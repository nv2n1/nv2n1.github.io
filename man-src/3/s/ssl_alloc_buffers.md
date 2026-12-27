---
title: "SSL_alloc_buffers(3)"
name: "ssl_alloc_buffers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_alloc_buffers/"
description: "SSL_free_buffers, SSL_alloc_buffers – manage SSL structure buffers"
---

<p>SSL_free_buffers, SSL_alloc_buffers – manage SSL structure buffers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_free_buffers(SSL *ssl);
 int SSL_alloc_buffers(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_free_buffers()</b> frees the read and write buffers of the given <b>ssl</b>. <b>SSL_alloc_buffers()</b> allocates the read and write buffers of the given <b>ssl</b>.</p>
<p>The <b>SSL_MODE_RELEASE_BUFFERS</b> mode releases read or write buffers whenever the buffers have been drained. These functions allow applications to manually control when buffers are freed and allocated.</p>
<p>After freeing the buffers, the buffers are automatically reallocated upon a new read or write. The <b>SSL_alloc_buffers()</b> does not need to be called, but can be used to make sure the buffers are preallocated. This can be used to avoid allocation during data processing or with <b>CRYPTO_set_mem_functions()</b> to control where and how buffers are allocated.</p>
<p>These functions are no-ops when used with QUIC SSL objects. For QUIC, <b>SSL_free_buffers()</b> always fails, and <b>SSL_alloc_buffers()</b> always succeeds.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>0 (Failure)</dt> 
<dd>The <b>SSL_free_buffers()</b> function returns 0 when there is pending data to be read or written. The <b>SSL_alloc_buffers()</b> function returns 0 when there is an allocation failure.</dd> 
<dt>1 (Success)</dt> 
<dd>The <b>SSL_free_buffers()</b> function returns 1 if the buffers have been freed. This value is also returned if the buffers had been freed before calling <b>SSL_free_buffers()</b>. The <b>SSL_alloc_buffers()</b> function returns 1 if the buffers have been allocated. This value is also returned if the buffers had been allocated before calling <b>SSL_alloc_buffers()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_free</b>(3), <b>SSL_clear</b>(3), <b>SSL_new</b>(3), <b>SSL_CTX_set_mode</b>(3), <b>CRYPTO_set_mem_functions</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
