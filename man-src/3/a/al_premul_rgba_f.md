---
title: "al_premul_rgba_f(3)"
name: "al_premul_rgba_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_premul_rgba_f/"
description: "al_premul_rgba_f – Allegro 5 API"
---

<p>al_premul_rgba_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_COLOR al_premul_rgba_f(float r, float g, float b, float a)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a shortcut for al_map_rgba_f(3alleg5)(r * a, g * a, b * a, a).</p>
<p>By default Allegro uses pre-multiplied alpha for transparent blending of bitmaps and primitives (see al_load_bitmap_flags(3alleg5) for a discussion of that feature). This means that if you want to tint a bitmap or primitive to be transparent you need to multiply the color components by the alpha components when you pass them to this function. For example:</p>
<dl> 
 
<dd> <pre>float r = 1;
float g = 0;
float b = 0;
float a = 0.5;
ALLEGRO_COLOR c = al_premul_rgba_f(r, g, b, a);
/* Draw the bitmap tinted red and half-transparent. */
al_draw_tinted_bitmap(bmp, c, 0, 0, 0);
    </pre> </dd>
</dl>
<p>This function can be called before Allegro is initialized.</p> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_map_rgba_f(3alleg5), al_premul_rgba(3alleg5)</p>
