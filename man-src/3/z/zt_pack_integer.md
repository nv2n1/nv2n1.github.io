---
title: "zt_pack_integer(3)"
name: "zt_pack_integer"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_pack_integer/"
description: "zt_pack_integer – pack an integer into a variant"
---

<p><code>zt_pack_integer</code> – pack an integer into a variant</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
zt_value
zt_pack_integer(intmax_t value, const char *source);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_pack_integer</code> packs an integer, as well as the string describing the expression evaluated to obtain it, into a variant-like <var>zt_value</var>. The source argument is retained by the value and is typically a constant string literal produced by the preprocessor.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_pack_integer</code> is only provided as a static inline function.</p> <h2>RETURN VALUES</h2>
<p>The packed value.</p> <h2>SEE ALSO</h2>
<p>zt_pack_nothing(3), zt_pack_integer(3), zt_pack_rune(3), zt_pack_integer(3), zt_pack_unsigned(3), zt_pack_string(3), zt_pack_pointer(3) zt_value(3),</p> <h2>HISTORY</h2>
<p><code>zt_pack_integer</code> first appeared in libzt 0.1</p>
<p>In libzt 0.3 the type of the first argument changed to <code>intmax_t</code>, to accommodate for wider values. The resulting value structure encodes the new corresponding kind, <code>ZT_INTMAX</code>. Note that <code>zt_value</code> objects created by programs compiled with earlier versions of libzt are still valid and are internally promoted to the wider type.</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
