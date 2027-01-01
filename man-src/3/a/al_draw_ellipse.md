---
title: "al_draw_ellipse(3)"
name: "al_draw_ellipse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_ellipse/"
description: "al_draw_ellipse – Allegro 5 API"
---

<p>al_draw_ellipse – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_ellipse(float cx, float cy, float rx, float ry,
   ALLEGRO_COLOR color, float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws an outlined ellipse.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>cx, cy - Center of the ellipse</dd> 
<dt>•</dt> 
<dd>rx, ry - Radii of the ellipse</dd> 
<dt>•</dt> 
<dd>color - Color of the ellipse</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the ellipse, pass &lt;= 0 to draw a hairline ellipse</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_filled_ellipse(3alleg5), al_draw_circle(3alleg5)</p>
