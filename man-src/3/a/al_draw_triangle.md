---
title: "al_draw_triangle(3)"
name: "al_draw_triangle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_triangle/"
description: "al_draw_triangle – Allegro 5 API"
---

<p>al_draw_triangle – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_triangle(float x1, float y1, float x2, float y2,
   float x3, float y3, ALLEGRO_COLOR color, float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws an outlined triangle.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>x1, y1, x2, y2, x3, y3 - Three points of the triangle</dd> 
<dt>•</dt> 
<dd>color - Color of the triangle</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the lines, pass &lt;= 0 to draw hairline lines</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_filled_triangle(3alleg5), al_draw_soft_triangle(3alleg5)</p>
