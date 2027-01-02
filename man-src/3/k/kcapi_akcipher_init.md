---
title: "kcapi_akcipher_init(3)"
name: "kcapi_akcipher_init"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_akcipher_init/"
description: "kcapi_akcipher_init – initialize cipher handle"
---

<p>kcapi_akcipher_init – initialize cipher handle</p> <h2>SYNOPSIS</h2>
<pre><code>int kcapi_akcipher_init(struct kcapi_handle ** handle, const char * ciphername, uint32_t flags);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[out] cipher handle filled during the call</p>
<p><i>ciphername</i></p>
<p>[in] kernel crypto API cipher name as specified in /proc/crypto</p>
<p><i>flags</i></p>
<p>[in] flags specifying the type of cipher handle</p> <h2>DESCRIPTION</h2>
<p>This function provides the initialization of an asymmetric cipher handle and establishes the connection to the kernel.</p>
<p>On success, a pointer to kcapi_handle object is returned in *handle. Function kcapi_akcipher_destroy should be called afterwards to free resources.</p>
<p><i>return</i> 0 upon success; -ENOENT - algorithm not available; -EOPNOTSUPP - AF_ALG family not available; -EINVAL - accept syscall failed -ENOMEM - cipher handle cannot be allocated</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
