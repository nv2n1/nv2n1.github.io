---
title: "fcft_precompose(3)"
name: "fcft_precompose"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_precompose/"
description: "fcft_precompose – pre-compose two wide characters into one"
---

<p>fcft_precompose – pre-compose two wide characters into one</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>bool fcft_precompose(</p><pre><code>const struct fcft_font *font, uint32_t base, uint32_t comb, bool *base_is_from_primary, bool *comb_is_from_primary, bool *composed_is_from_primary);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_precompose</b>() composes the <i>base</i> and <i>comb</i> wide characters into a single wide character. For example, <b>L'a'</b> + <b>L'\u0301'</b> can be combined to <b>L'á'</b>.</p>
<p>If <i>*_is_from_primary</i> are non-NULL, they will be <b>true</b> if the corresponding wide character exists in the primary font. If <b>false</b>, it does not exist in the primary font and <b>fcft_codepoint_rasterize</b>() will pick the glyph from one of the fallback fonts.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fcft_precompose</b>() returns a composed wide character. On error, <b>(uint32_t)-1</b> is returned.</p> <h2>SEE ALSO</h2>
<p><b>fcft_codepoint_rasterize</b>(), <b>fcft_kerning</b>()</p>
