---
title: "al_calculate_spline(3)"
name: "al_calculate_spline"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_calculate_spline/"
description: "al_calculate_spline – Allegro 5 API"
---

<p>al_calculate_spline – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_calculate_spline(float* dest, int stride, const float points[8],
   float thickness, int num_segments)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Calculates a Bézier spline given 4 control points. If thickness &lt;= 0, then num_segments of points are required in the destination, otherwise twice as many are needed. The destination buffer should consist of regularly spaced (by distance of stride bytes) doublets of floats, corresponding to x and y coordinates of the vertices.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>dest - The destination buffer</dd> 
<dt>•</dt> 
<dd>stride - Distance (in bytes) between starts of successive pairs of coordinates</dd> 
<dt>•</dt> 
<dd>points - An array of 4 pairs of coordinates of the 4 control points</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the spline ribbon</dd> 
<dt>•</dt> 
<dd>num_segments - The number of points to calculate</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_spline(3alleg5), al_calculate_arc(3alleg5), al_calculate_ribbon(3alleg5)</p>
