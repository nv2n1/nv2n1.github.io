---
title: "zt_location_at(3)"
name: "zt_location_at"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_location_at/"
description: "zt_location_at – pack file name and line number into a location value"
---

<p><code>zt_location_at</code> – pack file name and line number into a location value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
zt_location
zt_location_at(const char* fname, int lineno);</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_location_at</code> packs both arguments into a <code>zt_location</code>. It exists to facilitate packing a <code>zt_claim</code> value without any temporary variables. It is useful for support of C compilers that do not support structure literals.</p>
<p>For convenient definition of the current file and line number use the macro <code>ZT_CURRENT_LOCATION</code>()</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_location_at</code> is only provided as a static inline function.</p>
<p>The fname argument is retained by the value and is typically a constant string literal produced by the preprocessor.</p> <h2>RETURN VALUES</h2>
<p>A <code>zt_location</code> containing the given file name and line number.</p> <h2>SEE ALSO</h2>
<p>ZT_CURRENT_LOCATION(3), zt_location(3)</p> <h2>HISTORY</h2>
<p><code>zt_location_at</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
