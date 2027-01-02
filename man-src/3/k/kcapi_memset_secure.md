---
title: "kcapi_memset_secure(3)"
name: "kcapi_memset_secure"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_memset_secure/"
description: "kcapi_memset_secure – memset implementation that will not be optimized away by the compiler"
---

<p>kcapi_memset_secure – <b>memset</b> implementation that will not be optimized away by the compiler</p> <h2>SYNOPSIS</h2>
<pre><code>void kcapi_memset_secure(void * s, int c, size_t n);</code></pre><h2>ARGUMENTS</h2>
<p><i>s</i></p>
<p>[in] see <a href="/docs/linux/man/3-memset/">memset</a>(3)</p>
<p><i>c</i></p>
<p>[in] see <a href="/docs/linux/man/3-memset/">memset</a>(3)</p>
<p><i>n</i></p>
<p>[in] see <a href="/docs/linux/man/3-memset/">memset</a>(3)</p> <h2>DESCRIPTION</h2>
<p>The parameters, he logic and the return code is identical to <a href="/docs/linux/man/3-memset/">memset</a>(3).</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
