---
title: "al_load_bitmap_font(3)"
name: "al_load_bitmap_font"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_bitmap_font/"
description: "al_load_bitmap_font – Allegro 5 API"
---

<p>al_load_bitmap_font – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
ALLEGRO_FONT *al_load_bitmap_font(const char *fname)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Load a bitmap font from a file. This is done by first calling al_load_bitmap_flags(3alleg5) and then al_grab_font_from_bitmap(3alleg5).</p>
<p>If you wanted to load an old A4 font, for example, it would be better to load the bitmap yourself in order to call al_convert_mask_to_alpha(3alleg5) on it before passing it to al_grab_font_from_bitmap(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_load_bitmap_font_flags(3alleg5), al_load_font(3alleg5), al_load_bitmap_flags(3alleg5)</p>
