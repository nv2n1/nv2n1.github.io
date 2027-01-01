---
title: "al_draw_elliptical_arc(3)"
name: "al_draw_elliptical_arc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_elliptical_arc/"
description: "al_draw_elliptical_arc – Allegro 5 API"
---

<p>al_draw_elliptical_arc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_elliptical_arc(float cx, float cy, float rx, float ry, float start_theta,
   float delta_theta, ALLEGRO_COLOR color, float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws an elliptical arc.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>cx, cy - Center of the arc</dd> 
<dt>•</dt> 
<dd>rx, ry - Radii of the arc</dd> 
<dt>•</dt> 
<dd>color - Color of the arc</dd> 
<dt>•</dt> 
<dd>start_theta - The initial angle from which the arc is calculated in radians</dd> 
<dt>•</dt> 
<dd>delta_theta - Angular span of the arc in radians (pass a negative number to switch direction)</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the arc, pass &lt;= 0 to draw hairline arc</dd>
</dl> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_calculate_arc(3alleg5), al_draw_arc(3alleg5)</p>
