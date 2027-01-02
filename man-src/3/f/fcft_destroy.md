---
title: "fcft_destroy(3)"
name: "fcft_destroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_destroy/"
description: "fcft_destroy – free fcft_font objects"
---

<p>fcft_destroy – free fcft_font objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
void fcft_destroy(struct fcft_font *font);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_destroy</b>() frees the <b>fcft_font</b> object <i>font</i>, which must have been created with <b>fcft_from_name</b>() or <b>fcft_clone</b>().</p>
<p>After calling <b>fcft_destroy</b>(), <i>font</i> can no longer be used, and all references to <b>fcft_glyph</b> objects (retrieved with <b>fcft_codepoint_rasterize</b>()) are now invalid.</p>
<p><i>font</i> may be NULL, in which case <b>fcft_destroy</b>() is a no-op.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fcft_from_name</b>(), <b>fcft_from_name2</b>(), <b>fcft_clone</b>(), <b>fcft_codepoint_rasterize</b>()</p>
