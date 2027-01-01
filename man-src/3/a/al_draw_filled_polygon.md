---
title: "al_draw_filled_polygon(3)"
name: "al_draw_filled_polygon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_filled_polygon/"
description: "al_draw_filled_polygon – Allegro 5 API"
---

<p>al_draw_filled_polygon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_filled_polygon(const float *vertices, int vertex_count,
   ALLEGRO_COLOR color)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draw a filled, simple polygon. Simple means it does not have to be convex but must not be self-overlapping.</p>
<dl> 
<dt>•</dt> 
<dd>vertices - Interleaved array of (x, y) vertex coordinates</dd> 
<dt>•</dt> 
<dd>vertex_count - Number of vertices in the array</dd> 
<dt>•</dt> 
<dd>color - Color of the filled polygon</dd>
</dl>
<p>When the y-axis is facing downwards (the usual), the coordinates must be ordered anti-clockwise.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_polygon(3alleg5), al_draw_filled_polygon_with_holes(3alleg5)</p>
