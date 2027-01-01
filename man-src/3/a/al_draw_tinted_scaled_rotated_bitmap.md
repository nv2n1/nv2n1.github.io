---
title: "al_draw_tinted_scaled_rotated_bitmap(3)"
name: "al_draw_tinted_scaled_rotated_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_tinted_scaled_rotated_bitmap/"
description: "al_draw_tinted_scaled_rotated_bitmap – Allegro 5 API"
---

<p>al_draw_tinted_scaled_rotated_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_tinted_scaled_rotated_bitmap(ALLEGRO_BITMAP *bitmap,
   ALLEGRO_COLOR tint,
   float cx, float cy, float dx, float dy, float xscale, float yscale,
   float angle, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_scaled_rotated_bitmap(3alleg5) but multiplies all colors in the bitmap with the given color.</p>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SEE ALSO</h2>
<p>al_draw_tinted_bitmap(3alleg5)</p>
