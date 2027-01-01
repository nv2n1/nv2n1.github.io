---
title: "al_draw_pieslice(3)"
name: "al_draw_pieslice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_pieslice/"
description: "al_draw_pieslice – Allegro 5 API"
---

<p>al_draw_pieslice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_pieslice(float cx, float cy, float r, float start_theta,
   float delta_theta, ALLEGRO_COLOR color, float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a pieslice (outlined circular sector).</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>cx, cy - Center of the pieslice</dd> 
<dt>•</dt> 
<dd>r - Radius of the pieslice</dd> 
<dt>•</dt> 
<dd>color - Color of the pieslice</dd> 
<dt>•</dt> 
<dd>start_theta - The initial angle from which the pieslice is drawn in radians</dd> 
<dt>•</dt> 
<dd>delta_theta - Angular span of the pieslice in radians (pass a negative number to switch direction)</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the circle, pass &lt;= 0 to draw hairline pieslice</dd>
</dl> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_filled_pieslice(3alleg5)</p>
