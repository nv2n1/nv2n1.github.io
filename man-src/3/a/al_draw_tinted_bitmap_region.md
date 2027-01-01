---
title: "al_draw_tinted_bitmap_region(3)"
name: "al_draw_tinted_bitmap_region"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_tinted_bitmap_region/"
description: "al_draw_tinted_bitmap_region – Allegro 5 API"
---

<p>al_draw_tinted_bitmap_region – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_tinted_bitmap_region(ALLEGRO_BITMAP *bitmap,
   ALLEGRO_COLOR tint,
   float sx, float sy, float sw, float sh, float dx, float dy,
   int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_bitmap_region(3alleg5) but multiplies all colors in the bitmap with the given color.</p>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SEE ALSO</h2>
<p>al_draw_tinted_bitmap(3alleg5)</p>
