---
title: "al_draw_ribbon(3)"
name: "al_draw_ribbon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_ribbon/"
description: "al_draw_ribbon – Allegro 5 API"
---

<p>al_draw_ribbon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_ribbon(const float *points, int points_stride, ALLEGRO_COLOR color,
   float thickness, int num_segments)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a ribbon given an array of points. The ribbon will go through all of the passed points. The points buffer should consist of regularly spaced doublets of floats, corresponding to x and y coordinates of the vertices.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>points - An array of coordinate pairs (x and y) for each point</dd> 
<dt>•</dt> 
<dd>points_stride - Distance (in bytes) between starts of successive pairs of coordinates in the points buffer</dd> 
<dt>•</dt> 
<dd>color - Color of the spline</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the spline, pass &lt;= 0 to draw hairline spline</dd> 
<dt>•</dt> 
<dd>num_segments - The number of segments</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_calculate_ribbon(3alleg5)</p>
