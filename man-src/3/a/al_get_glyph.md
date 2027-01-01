---
title: "al_get_glyph(3)"
name: "al_get_glyph"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_glyph/"
description: "al_get_glyph – Allegro 5 API"
---

<p>al_get_glyph – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_ttf.h&gt;
bool al_get_glyph(const ALLEGRO_FONT *f, int prev_codepoint, int codepoint, ALLEGRO_GLYPH *glyph)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets all the information about a glyph, including the bitmap, needed to draw it yourself. prev_codepoint is the codepoint in the string before the one you want to draw and is used for kerning. codepoint is the character you want to get info about. You should clear the `glyph' structure to 0 with memset before passing it to this function for future compatibility.</p> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This API is new and subject to refinement.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_GLYPH(3alleg5)</p>
