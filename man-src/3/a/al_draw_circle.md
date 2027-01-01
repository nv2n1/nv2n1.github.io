---
title: "al_draw_circle(3)"
name: "al_draw_circle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_circle/"
description: "al_draw_circle – Allegro 5 API"
---

<p>al_draw_circle – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_circle(float cx, float cy, float r, ALLEGRO_COLOR color,
   float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws an outlined circle.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>cx, cy - Center of the circle</dd> 
<dt>•</dt> 
<dd>r - Radius of the circle</dd> 
<dt>•</dt> 
<dd>color - Color of the circle</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the circle, pass &lt;= 0 to draw a hairline circle</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_filled_circle(3alleg5), al_draw_ellipse(3alleg5)</p>
