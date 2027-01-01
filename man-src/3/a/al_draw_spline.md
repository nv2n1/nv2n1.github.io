---
title: "al_draw_spline(3)"
name: "al_draw_spline"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_spline/"
description: "al_draw_spline – Allegro 5 API"
---

<p>al_draw_spline – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_spline(const float points[8], ALLEGRO_COLOR color, float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a Bézier spline given 4 control points.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>points - An array of 4 pairs of coordinates of the 4 control points</dd> 
<dt>•</dt> 
<dd>color - Color of the spline</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the spline, pass &lt;= 0 to draw a hairline spline</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_calculate_spline(3alleg5)</p>
