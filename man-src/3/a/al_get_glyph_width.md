---
title: "al_get_glyph_width(3)"
name: "al_get_glyph_width"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_glyph_width/"
description: "al_get_glyph_width – Allegro 5 API"
---

<p>al_get_glyph_width – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
int al_get_glyph_width(const ALLEGRO_FONT *f, int codepoint)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns the width in pixels of the glyph that corresponds with codepoint in the font font. Returns zero if the font does not have such a glyph.</p> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_draw_glyph(3alleg5), al_get_glyph_dimensions(3alleg5), al_get_glyph_advance(3alleg5).</p>
