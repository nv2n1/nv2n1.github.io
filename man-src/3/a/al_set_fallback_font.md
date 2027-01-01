---
title: "al_set_fallback_font(3)"
name: "al_set_fallback_font"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_fallback_font/"
description: "al_set_fallback_font – Allegro 5 API"
---

<p>al_set_fallback_font – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_set_fallback_font(ALLEGRO_FONT *font, ALLEGRO_FONT *fallback)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets a font which is used instead if a character is not present. Can be chained, but make sure there is no loop as that would crash the application! Pass NULL to remove a fallback font again.</p> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_get_fallback_font(3alleg5), al_draw_glyph(3alleg5), al_draw_text(3alleg5)</p>
