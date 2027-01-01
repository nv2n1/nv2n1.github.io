---
title: "al_draw_tinted_bitmap(3)"
name: "al_draw_tinted_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_tinted_bitmap/"
description: "al_draw_tinted_bitmap – Allegro 5 API"
---

<p>al_draw_tinted_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_draw_tinted_bitmap(ALLEGRO_BITMAP *bitmap, ALLEGRO_COLOR tint,
   float dx, float dy, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_bitmap(3alleg5) but multiplies all colors in the bitmap with the given color. For example:</p>
<dl> 
 
<dd> <pre>al_draw_tinted_bitmap(bitmap, al_map_rgba_f(0.5, 0.5, 0.5, 0.5), x, y, 0);
    </pre> </dd>
</dl>
<p>The above will draw the bitmap 50% transparently (r/g/b values need to be pre-multiplied with the alpha component with the default blend mode).</p>
<dl> 
 
<dd> <pre>al_draw_tinted_bitmap(bitmap, al_map_rgba_f(1, 0, 0, 1), x, y, 0);
    </pre> </dd>
</dl>
<p>The above will only draw the red component of the bitmap.</p>
<p>See al_draw_bitmap(3alleg5) for a note on restrictions on which bitmaps can be drawn where.</p> <h2>SEE ALSO</h2>
<p>al_draw_bitmap(3alleg5)</p>
