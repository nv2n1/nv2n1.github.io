---
title: "al_draw_bitmap_region(3)"
name: "al_draw_bitmap_region"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_bitmap_region/"
description: "al_draw_bitmap_region – Allegro 5 API"
---

<p>al_draw_bitmap_region – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_bitmap_region(ALLEGRO_BITMAP *bitmap,
   float sx, float sy, float sw, float sh, float dx, float dy, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a region of the given bitmap to the target bitmap.</p>
<dl> 
<dt>•</dt> 
<dd>sx - source x</dd> 
<dt>•</dt> 
<dd>sy - source y</dd> 
<dt>•</dt> 
<dd>sw - source width (width of region to blit)</dd> 
<dt>•</dt> 
<dd>sh - source height (height of region to blit)</dd> 
<dt>•</dt> 
<dd>dx - destination x</dd> 
<dt>•</dt> 
<dd>dy - destination y</dd> 
<dt>•</dt> 
<dd>flags - same as for al_draw_bitmap(3alleg5)</dd>
</dl>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SEE ALSO</h2>
<p>al_draw_bitmap(3alleg5), al_draw_scaled_bitmap(3alleg5), al_draw_rotated_bitmap(3alleg5), al_draw_scaled_rotated_bitmap(3alleg5)</p>
