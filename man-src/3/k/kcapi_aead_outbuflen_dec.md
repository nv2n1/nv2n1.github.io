---
title: "kcapi_aead_outbuflen_dec(3)"
name: "kcapi_aead_outbuflen_dec"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_outbuflen_dec/"
description: "kcapi_aead_outbuflen_dec – return minimum decryption output buffer length"
---

<p>kcapi_aead_outbuflen_dec – return minimum decryption output buffer length</p> <h2>SYNOPSIS</h2>
<pre><code>size_t kcapi_aead_outbuflen_dec(struct kcapi_handle * handle, size_t inlen, size_t assoclen, size_t taglen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>inlen</i></p>
<p>[in] size of ciphertext</p>
<p><i>assoclen</i></p>
<p>[in] size of associated data (AD)</p>
<p><i>taglen</i></p>
<p>[in] size of authentication tag</p> <h2>DESCRIPTION</h2>
<p><i>return</i> minimum size of output data length in bytes</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
