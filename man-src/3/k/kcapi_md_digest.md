---
title: "kcapi_md_digest(3)"
name: "kcapi_md_digest"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_md_digest/"
description: "kcapi_md_digest – calculate message digest on buffer (one-shot)"
---

<p>kcapi_md_digest – calculate message digest on buffer (one-shot)</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_md_digest(struct kcapi_handle * handle, const uint8_t * in, size_t inlen, uint8_t * out, size_t outlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>in</i></p>
<p>[in] buffer with input data</p>
<p><i>inlen</i></p>
<p>[in] length of input buffer</p>
<p><i>out</i></p>
<p>[out] buffer for message digest</p>
<p><i>outlen</i></p>
<p>[in] length of out</p> <h2>DESCRIPTION</h2>
<p>With this one-shot function, a message digest of the given buffer is generated. The output buffer must be allocated by the caller and have at least the length of the message digest size for the chosen message digest.</p>
<p>The message digest handle must have been initialized, potentially by also setting the key using the generic message digest API functions.</p>
<p>The input buffer can be at most INT_MAX in size.</p>
<p><i>return</i> size of message digest upon success; -EIO - data cannot be obtained; -ENOMEM - buffer is too small for the complete message digest, the buffer is filled with the truncated message digest</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
