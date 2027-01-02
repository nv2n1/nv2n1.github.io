---
title: "fcft_kerning(3)"
name: "fcft_kerning"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_kerning/"
description: "fcft_kerning – calculate kerning distance between two wide characters"
---

<p>fcft_kerning – calculate kerning distance between two wide characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>bool fcft_kerning(</p><pre><code>struct fcft_font *font, uint32_t left, uint32_t right, long *restrict x, long *restrict y);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_kerning</b>() calculates the kerning distances <i>x</i> (horizontal) and <i>y</i> (vertical) between the two wide characters <i>left</i> and <i>right</i>, in pixels.</p>
<p>Both characters must exist in the primary font.</p>
<p><b>fcft_kerning</b>() is just a convenience function around <b>FT_Get_Kerning</b>() and as such, it only supports legacy <i>kern</i> tables. In particular, OpenType fonts' <i>GPOS</i> tables are <b>not</b> supported. fcft is not a text shaping library.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fcft_kerning</b>() returns true, and <i>x</i> and <i>y</i> are updated with the kerning distance, in pixels.</p>
<p>On error, false is returned. This may happen for several reasons:</p>

<ul> <li>The primary font does not have any kerning information.</li> <li>One, or both, of the two characters have no corresponding glyph in the primary font.</li> <li>There is no kerning information for this character combination.</li>
</ul> <h2>EXAMPLE</h2>
<p>See <b>fcft_from_name</b>()</p>
