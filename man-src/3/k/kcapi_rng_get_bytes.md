---
title: "kcapi_rng_get_bytes(3)"
name: "kcapi_rng_get_bytes"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_rng_get_bytes/"
description: "kcapi_rng_get_bytes – Convenience function to generate random bytes"
---

<p>kcapi_rng_get_bytes – Convenience function to generate random bytes</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_rng_get_bytes(uint8_t * buffer, size_t outlen);</code></pre><h2>ARGUMENTS</h2>
<p><i>buffer</i></p>
<p>[out] filled with the random number</p>
<p><i>outlen</i></p>
<p>[in] buffer length</p> <h2>DESCRIPTION</h2>
<p>This convenience function generates random bytes of the size of outlen and stores them into the provided buffer.</p>
<p><i>return</i> size of random number generated upon success; -EIO - data cannot be obtained</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
