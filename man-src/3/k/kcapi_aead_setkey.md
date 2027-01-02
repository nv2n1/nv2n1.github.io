---
title: "kcapi_aead_setkey(3)"
name: "kcapi_aead_setkey"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_setkey/"
description: "kcapi_aead_setkey – set the key for the AEAD handle"
---

<p>kcapi_aead_setkey – set the key for the AEAD handle</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_aead_setkey(struct kcapi_handle * handle, const uint8_t * key, uint32_t keylen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>key</i></p>
<p>[in] key buffer</p>
<p><i>keylen</i></p>
<p>[in] length of key buffer</p> <h2>DESCRIPTION</h2>
<p>With this function, the caller sets the key for subsequent encryption or decryption operations.</p>
<p>After the caller provided the key, the caller may securely destroy the key as it is now maintained by the kernel.</p>
<p><i>return</i> 0 upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
