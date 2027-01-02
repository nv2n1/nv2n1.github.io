---
title: "zt_pack_nothing(3)"
name: "zt_pack_nothing"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_pack_nothing/"
description: "zt_pack_nothing – pack nothing into a variant"
---

<p><code>zt_pack_nothing</code> – pack nothing into a variant</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
zt_value
zt_pack_nothing(void);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_pack_nothing</code> returns an initialized, empty value.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_pack_nothing</code> is only provided as a static inline function.</p> <h2>RETURN VALUES</h2>
<p>The empty value.</p> <h2>SEE ALSO</h2>
<p>zt_pack_nothing(3), zt_pack_nothing(3), zt_pack_rune(3), zt_pack_integer(3), zt_pack_unsigned(3), zt_pack_string(3), zt_pack_pointer(3) zt_value(3),</p> <h2>HISTORY</h2>
<p><code>zt_pack_nothing</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
