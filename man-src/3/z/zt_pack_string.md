---
title: "zt_pack_string(3)"
name: "zt_pack_string"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_pack_string/"
description: "zt_pack_string – pack an C string into a variant"
---

<p><code>zt_pack_string</code> – pack an C string into a variant</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
zt_value
zt_pack_string(const char *value, const char *source);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_pack_string</code> packs an C string, as well as the string describing the expression evaluated to obtain it, into a variant-like <var>zt_value</var>. The source argument is retained by the value and is typically a constant string literal produced by the preprocessor.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_pack_string</code> is only provided as a static inline function.</p>
<p>Memory referenced by the string is not copied. It is assumed that the memory reference stays valid during the execution of the verification of an assertion that relies on the <code>zt_value</code>.</p> <h2>RETURN VALUES</h2>
<p>The packed value.</p> <h2>SEE ALSO</h2>
<p>zt_pack_nothing(3), zt_pack_string(3), zt_pack_rune(3), zt_pack_string(3), zt_pack_string(3), zt_pack_string(3), zt_pack_pointer(3) zt_value(3),</p> <h2>HISTORY</h2>
<p><code>zt_pack_string</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
