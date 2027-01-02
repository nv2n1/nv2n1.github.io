---
title: "kcapi_cipher_ivsize(3)"
name: "kcapi_cipher_ivsize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_cipher_ivsize/"
description: "kcapi_cipher_ivsize – return size of IV required for cipher"
---

<p>kcapi_cipher_ivsize – return size of IV required for cipher</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_cipher_ivsize(struct kcapi_handle * handle);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p> <h2>DESCRIPTION</h2>
<p><i>return</i> &gt; 0 specifying the IV size; 0 on error</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
