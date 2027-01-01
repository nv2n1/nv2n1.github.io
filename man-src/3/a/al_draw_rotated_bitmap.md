---
title: "al_draw_rotated_bitmap(3)"
name: "al_draw_rotated_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_rotated_bitmap/"
description: "al_draw_rotated_bitmap – Allegro 5 API"
---

<p>al_draw_rotated_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_rotated_bitmap(ALLEGRO_BITMAP *bitmap,
   float cx, float cy, float dx, float dy, float angle, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a rotated version of the given bitmap to the target bitmap. The bitmap is rotated by `angle' radians clockwise.</p>
<p>The point at cx/cy relative to the upper left corner of the bitmap will be drawn at dx/dy and the bitmap is rotated around this point. If cx,cy is 0,0 the bitmap will rotate around its upper left corner.</p>
<dl> 
<dt>•</dt> 
<dd>cx - center x (relative to the bitmap)</dd> 
<dt>•</dt> 
<dd>cy - center y (relative to the bitmap)</dd> 
<dt>•</dt> 
<dd>dx - destination x</dd> 
<dt>•</dt> 
<dd>dy - destination y</dd> 
<dt>•</dt> 
<dd>angle - angle by which to rotate (radians)</dd> 
<dt>•</dt> 
<dd>flags - same as for al_draw_bitmap(3alleg5)</dd>
</dl>
<p>Example</p>
<dl> 
 
<dd> <pre>float w = al_get_bitmap_width(bitmap);
float h = al_get_bitmap_height(bitmap);
al_draw_rotated_bitmap(bitmap, w / 2, h / 2, x, y, ALLEGRO_PI / 2, 0);
    </pre> </dd>
</dl>
<p>The above code draws the bitmap centered on x/y and rotates it 90° clockwise.</p>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SEE ALSO</h2>
<p>al_draw_bitmap(3alleg5), al_draw_bitmap_region(3alleg5), al_draw_scaled_bitmap(3alleg5), al_draw_scaled_rotated_bitmap(3alleg5)</p>
