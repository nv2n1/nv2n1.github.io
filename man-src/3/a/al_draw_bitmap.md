---
title: "al_draw_bitmap(3)"
name: "al_draw_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_bitmap/"
description: "al_draw_bitmap – Allegro 5 API"
---

<p>al_draw_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_bitmap(ALLEGRO_BITMAP *bitmap, float dx, float dy, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws an unscaled, unrotated bitmap at the given position to the current target bitmap (see al_set_target_bitmap(3alleg5)).</p>
<p>flags can be a combination of:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_FLIP_HORIZONTAL - flip the bitmap about the y-axis</dd> 
<dt>•</dt> 
<dd>ALLEGRO_FLIP_VERTICAL - flip the bitmap about the x-axis</dd>
</dl> <p><i>Note:</i> The current target bitmap must be a different bitmap. Drawing a bitmap to itself (or to a sub-bitmap of itself) or drawing a sub-bitmap to its parent (or another sub-bitmap of its parent) are not currently supported. To copy part of a bitmap into the same bitmap simply use a temporary bitmap instead.</p> <p><i>Note:</i> The backbuffer (or a sub-bitmap thereof) can not be transformed, blended or tinted. If you need to draw the backbuffer draw it to a temporary bitmap first with no active transformation (except translation). Blending and tinting settings/parameters will be ignored. This does not apply when drawing into a memory bitmap.</p> <h2>SEE ALSO</h2>
<p>al_draw_bitmap_region(3alleg5), al_draw_scaled_bitmap(3alleg5), al_draw_rotated_bitmap(3alleg5), al_draw_scaled_rotated_bitmap(3alleg5)</p>
