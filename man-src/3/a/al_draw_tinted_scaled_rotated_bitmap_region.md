---
title: "al_draw_tinted_scaled_rotated_bitmap_region(3)"
name: "al_draw_tinted_scaled_rotated_bitmap_region"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_tinted_scaled_rotated_bitmap_region/"
description: "al_draw_tinted_scaled_rotated_bitmap_region – Allegro 5 API"
---

<p>al_draw_tinted_scaled_rotated_bitmap_region – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_tinted_scaled_rotated_bitmap_region(ALLEGRO_BITMAP *bitmap,
   float sx, float sy, float sw, float sh,
   ALLEGRO_COLOR tint,
   float cx, float cy, float dx, float dy, float xscale, float yscale,
   float angle, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_tinted_scaled_rotated_bitmap(3alleg5) but you specify an area within the bitmap to be drawn.</p>
<p>You can get the same effect with a sub bitmap:</p>
<dl> 
 
<dd> <pre>al_draw_tinted_scaled_rotated_bitmap(bitmap, sx, sy, sw, sh, tint,
    cx, cy, dx, dy, xscale, yscale, angle, flags);
/* This draws the same: */
sub_bitmap = al_create_sub_bitmap(bitmap, sx, sy, sw, sh);
al_draw_tinted_scaled_rotated_bitmap(sub_bitmap, tint, cx, cy,
    dx, dy, xscale, yscale, angle, flags);
    </pre> </dd>
</dl>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_tinted_bitmap(3alleg5)</p>
