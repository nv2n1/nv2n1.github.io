---
title: "kcapi_cipher_stream_init_enc(3)"
name: "kcapi_cipher_stream_init_enc"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_stream_init_enc/"
description: "kcapi_cipher_stream_init_enc – start an encryption operation (stream)"
---

<p>kcapi_cipher_stream_init_enc – start an encryption operation (stream)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_cipher_stream_init_enc(struct kcapi_handle * handle, const uint8_t * iv, struct iovec * iov, size_t iovlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>iv</i></p>
<p>[in] IV to be used for cipher operation</p>
<p><i>iov</i></p>
<p>[in] scatter/gather list with data to be encrypted. This is the pointer to the first iov entry if an array of iov entries is supplied. See <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) for details on how iov is to be used. This pointer may be NULL if no data to be encrypted is available at the point of the call.</p>
<p><i>iovlen</i></p>
<p>[in] number of scatter/gather list elements. If iov is NULL, this value must be zero.</p> <h2>DESCRIPTION</h2>
<p>A stream encryption operation is started with this call. Multiple successive <b>kcapi_cipher_stream_update</b> function calls can be invoked to send more plaintext data to be encrypted. The kernel buffers the input until <b>kcapi_cipher_stream_op</b> picks up the encrypted data. Once plaintext is encrypted during the <b>kcapi_cipher_stream_op</b> it is removed from the kernel buffer.</p>
<p>The function calls of <b>kcapi_cipher_stream_update</b> and <b>kcapi_cipher_stream_op</b> can be mixed, even by multiple threads of an application.</p>
<p>The IV buffer must be exactly <b>kcapi_cipher_ivsize</b> bytes in size.</p>
<p><i>return</i> number of bytes sent to the kernel upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
