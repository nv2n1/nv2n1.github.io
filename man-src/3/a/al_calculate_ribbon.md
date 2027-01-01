---
title: "al_calculate_ribbon(3)"
name: "al_calculate_ribbon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_calculate_ribbon/"
description: "al_calculate_ribbon – Allegro 5 API"
---

<p>al_calculate_ribbon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_calculate_ribbon(float* dest, int dest_stride, const float *points,
   int points_stride, float thickness, int num_segments)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Calculates a ribbon given an array of points. The ribbon will go through all of the passed points. If thickness &lt;= 0, then num_segments of points are required in the destination buffer, otherwise twice as many are needed. The destination and the points buffer should consist of regularly spaced doublets of floats, corresponding to x and y coordinates of the vertices.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>dest - Pointer to the destination buffer</dd> 
<dt>•</dt> 
<dd>dest_stride - Distance (in bytes) between starts of successive pairs of coordinates in the destination buffer</dd> 
<dt>•</dt> 
<dd>points - An array of pairs of coordinates for each point</dd> 
<dt>•</dt> 
<dd>points_stride - Distance (in bytes) between starts of successive pairs of coordinates in the points buffer</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the spline ribbon</dd> 
<dt>•</dt> 
<dd>num_segments - The number of points to calculate</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_ribbon(3alleg5), al_calculate_arc(3alleg5), al_calculate_spline(3alleg5)</p>
