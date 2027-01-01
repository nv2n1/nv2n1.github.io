---
title: "al_draw_scaled_rotated_bitmap(3)"
name: "al_draw_scaled_rotated_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_scaled_rotated_bitmap/"
description: "al_draw_scaled_rotated_bitmap – Allegro 5 API"
---

<p>al_draw_scaled_rotated_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_scaled_rotated_bitmap(ALLEGRO_BITMAP *bitmap,
   float cx, float cy, float dx, float dy, float xscale, float yscale,
   float angle, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_rotated_bitmap(3alleg5), but can also scale the bitmap.</p>
<p>The point at cx/cy in the bitmap will be drawn at dx/dy and the bitmap is rotated and scaled around this point.</p>
<dl> 
<dt>•</dt> 
<dd>cx - center x</dd> 
<dt>•</dt> 
<dd>cy - center y</dd> 
<dt>•</dt> 
<dd>dx - destination x</dd> 
<dt>•</dt> 
<dd>dy - destination y</dd> 
<dt>•</dt> 
<dd>xscale - how much to scale on the x-axis (e.g. 2 for twice the size)</dd> 
<dt>•</dt> 
<dd>yscale - how much to scale on the y-axis</dd> 
<dt>•</dt> 
<dd>angle - angle by which to rotate (radians)</dd> 
<dt>•</dt> 
<dd>flags - same as for al_draw_bitmap(3alleg5)</dd>
</dl>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SEE ALSO</h2>
<p>al_draw_bitmap(3alleg5), al_draw_bitmap_region(3alleg5), al_draw_scaled_bitmap(3alleg5), al_draw_rotated_bitmap(3alleg5)</p>
