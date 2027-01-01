---
title: "al_load_font(3)"
name: "al_load_font"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_font/"
description: "al_load_font – Allegro 5 API"
---

<p>al_load_font – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
ALLEGRO_FONT *al_load_font(char const *filename, int size, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads a font from disk. This will use al_load_bitmap_font_flags(3alleg5) if you pass the name of a known bitmap format, or else al_load_ttf_font(3alleg5).</p>
<p>The flags parameter is passed through to either of those functions. Bitmap and TTF fonts are also affected by the current [bitmap flags]al_set_new_bitmap_flags(3alleg5) at the time the font is loaded.</p> <h2>SEE ALSO</h2>
<p>al_destroy_font(3alleg5), al_init_font_addon(3alleg5), al_register_font_loader(3alleg5), al_load_bitmap_font_flags(3alleg5), al_load_ttf_font(3alleg5)</p>
