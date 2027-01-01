---
title: "unicode::decompose_default_reallocate(3)"
name: "unicode-decompose_default_reallocate"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-decompose_default_reallocate/"
description: "unicode::canonical, unicode::decompose, unicode::decompose_default_reallocate, unicode::compose, unicode::compose_default_callback – unicode canonical normalization and denormalization"
---

<p>unicode::canonical, unicode::decompose, unicode::decompose_default_reallocate, unicode::compose, unicode::compose_default_callback – unicode canonical normalization and denormalization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
constexpr int decompose_flag_qc=UNICODE_DECOMPOSE_FLAG_QC;
constexpr int decompose_flag_compat=UNICODE_DECOMPOSE_FLAG_COMPAT;
constexpr int compose_flag_removeunused=UNICODE_COMPOSE_FLAG_REMOVEUNUSED;
constexpr int compose_flag_oneshot=UNICODE_COMPOSE_FLAG_ONESHOT;
void decompose_default_reallocate(std::u32string &amp;string, const std::vector&lt;std::tuple&lt;size_t, size_t&gt;&gt; &amp;list);
void decompose(std::u32string &amp;string, int flags=0, const std::function&lt;void (std::u32string &amp;, const std::vector&lt;std::tuple&lt;size_t, size_t&gt;&gt;)&gt; &amp;reallocate=decompose_default_reallocate);
void compose_default_callback(unicode_composition_t &amp;compositions);
void compose(std::u32string &amp;string, int flags=0, const std::function&lt;void (unicode_composition_t &amp;)&gt; &amp;cb=compose_default_reallocate);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement the C++ interface for the <b>Unicode Canonical Decomposition and Composition</b>[1], See the description of the underlying <b>unicode_canonical</b>(3) C library API for more information. C++ specific notes:</p>

<p>•The C++ decomposition <i>reallocate</i> callback receives a single vector of <i>offset</i> and <i>size</i> tuples instead of two separate arrays or vectors. <b>unicode::decompose_default_reallocate</b>() is the C++ version of the default <i>reallocate</i> callback. It receives the receiving the same tuple vector parameter, too. The C++ interface use std::u32strings to represent Unicode text strings, and <b>unicode::decompose_default_reallocate</b>() <b>resize</b>s it.</p><p>Like the C callback, the C++ one gets called 0 or more times.</p> 
<p>•<b>unicode::compose</b>() takes care of initializing, applying, and de-initialization the unicode_composition_t object, for decomposition. The callback receives a reference to the unicode_composition_t object, which the callback should not modify in any way.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode_canonical</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Unicode Canonical Decomposition and Composition</dd>
</dl>
<p>https://www.unicode.org/reports/tr15/tr15-57.html</p>
