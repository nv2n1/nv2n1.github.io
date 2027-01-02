---
title: "fcft_capabilities(3)"
name: "fcft_capabilities"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_capabilities/"
description: "fcft_capabilities – available optional library capabilities"
---

<p>fcft_capabilities – available optional library capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;
enum fcft_capabilities fcft_capabilities(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_capabilities</b>() returns a bitmask of enabled optional library capabilities:</p>
 <pre>enum fcft_capabilities {
    FCFT_CAPABILITY_GRAPHEME_SHAPING = 0x1,  /* Since 2.3.0 */
    FCFT_CAPABILITY_TEXT_RUN_SHAPING = 0x2,  /* Since 2.4.0 */
    FCFT_CAPABILITY_SVG = 0x4,               /* Since 3.1.0 */
};</pre> <h2>FCFT_CAPABILITY_GRAPHEME_SHAPING</h2>
<p>fcft can do grapheme shaping (using HarfBuzz), and <b>fcft_grapheme_rasterize</b>() can be expected to return non-NULL.</p> <h2>FCFT_CAPABILITY_TEXT_RUN_SHAPING</h2>
<p>fcft can do text-run shaping (using HarfBuzz), and <b>fcft_text_run_rasterize</b>() can be expected to return non-NULL.</p> <h2>FCFT_CAPABILITY_SVG</h2>
<p>fcft can rasterize glyphs from OT-SVG fonts.</p> <h2>SEE ALSO</h2>
<p><b>fcft_grapheme_glyph_rasterize</b>(), <b>fcft_text_run_rasterize</b>()</p>
