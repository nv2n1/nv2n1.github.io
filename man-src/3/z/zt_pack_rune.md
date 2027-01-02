---
title: "zt_pack_rune(3)"
name: "zt_pack_rune"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_pack_rune/"
description: "zt_pack_rune – pack a character into a variant"
---

<p><code>zt_pack_rune</code> – pack a character into a variant</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
zt_value
zt_pack_rune(int value, const char *source);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_pack_rune</code> packs a rune, as well as the string describing the expression evaluated to obtain it, into a variant-like <var>zt_value</var>. The source argument is retained by the value and is typically a constant string literal produced by the preprocessor.</p>
<p>Runes are generalized characters. Unlike char, they are never negative and can be though of as Unicode code points.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_pack_rune</code>() compensates for signed negative characters by masking them with 0xFF.</p> <h2>RETURN VALUES</h2>
<p>The packed value.</p> <h2>SEE ALSO</h2>
<p>zt_pack_nothing(3), zt_pack_integer(3), zt_pack_rune(3), zt_pack_integer(3), zt_pack_unsigned(3), zt_pack_string(3), zt_pack_pointer(3) zt_value(3),</p> <h2>HISTORY</h2>
<p><code>zt_pack_rune</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
