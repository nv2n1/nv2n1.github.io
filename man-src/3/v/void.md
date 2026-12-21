---
title: "void(3)"
name: "void"
section: "3"
letter: "v"
url: "/docs/linux/man/3-void/"
description: "void – abstract type"
---

<p>void – abstract type</p> <h2>SYNOPSIS</h2>
<pre><code>void *</code></pre><h2>DESCRIPTION</h2>
<p>A pointer to any object type may be converted to a pointer to <i>void</i> and back. POSIX further requires that any pointer, including pointers to functions, may be converted to a pointer to <i>void</i> and back.</p>
<p>Conversions from and to any other pointer type are done implicitly, not requiring casts at all. Note that this feature prevents any kind of type checking: the programmer should be careful not to convert a <i>void *</i> value to a type incompatible to that of the underlying data, because that would result in undefined behavior.</p>
<p>This type is useful in function parameters and return value to allow passing values of any type. The function will typically use some mechanism to know the real type of the data being passed via a pointer to <i>void</i>.</p>
<p>A value of this type can't be dereferenced, as it would give a value of type <i>void</i>, which is not possible. Likewise, pointer arithmetic is not possible with this type. However, in GNU C, pointer arithmetic is allowed as an extension to the standard; this is done by treating the size of a <i>void</i> or of a function as 1. A consequence of this is that <i>sizeof</i> is also allowed on <i>void</i> and on function types, and returns 1.</p> <h3>Use with <a href="/docs/linux/man/3-printf/">printf</a>(3) and <a href="/docs/linux/man/3-scanf/">scanf</a>(3)</h3>
<p>The conversion specifier for <i>void *</i> for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions is <b>p</b>.</p> <h2>VERSIONS</h2>
<p>The POSIX requirement about compatibility between <i>void *</i> and function pointers was added in POSIX.1-2008 Technical Corrigendum 1 (2013).</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-1990.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b><a href="/docs/linux/man/3-intptr_t/">intptr_t</a></b>(3type)</p>
