---
title: "kcapi_aead_setassoclen(3)"
name: "kcapi_aead_setassoclen"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_setassoclen/"
description: "kcapi_aead_setassoclen – set authentication data size"
---

<p>kcapi_aead_setassoclen – set authentication data size</p> <h2>SYNOPSIS</h2>
<pre><code>void kcapi_aead_setassoclen(struct kcapi_handle * handle, size_t assoclen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>assoclen</i></p>
<p>[in] length of associated data length</p> <h2>DESCRIPTION</h2>
<p>The associated data is retained in the cipher handle. During initialization of a cipher handle, it is sent to the kernel. The kernel cipher implementations may verify the appropriateness of the authentication data size and may return an error during initialization if the authentication size is not considered appropriate.</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
