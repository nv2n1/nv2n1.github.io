---
title: "al_calculate_arc(3)"
name: "al_calculate_arc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_calculate_arc/"
description: "al_calculate_arc – Allegro 5 API"
---

<p>al_calculate_arc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_calculate_arc(float* dest, int stride, float cx, float cy,
   float rx, float ry, float start_theta, float delta_theta, float thickness,
   int num_points)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When thickness &lt;= 0 this function computes positions of num_points regularly spaced points on an elliptical arc. When thickness &gt; 0 this function computes two sets of points, obtained as follows: the first set is obtained by taking the points computed in the thickness &lt;= 0 case and shifting them by thickness / 2 outward, in a direction perpendicular to the arc curve. The second set is the same, but shifted thickness / 2 inward relative to the arc. The two sets of points are interleaved in the destination buffer (i.e. the first pair of points will be collinear with the arc center, the first point of the pair will be farther from the center than the second point; the next pair will also be collinear, but at a different angle and so on).</p>
<p>The destination buffer dest is interpreted as a set of regularly spaced pairs of floats, each pair holding the coordinates of the corresponding point on the arc. The two floats in the pair are adjacent, and the distance (in bytes) between the addresses of the first float in two successive pairs is stride. For example, if you have a tightly packed array of floats with no spaces between pairs, then stride will be exactly 2 * sizeof(float).</p>
<p>Example with thickness &lt;= 0:</p>
<dl> 
 
<dd> <pre>const int num_points = 4;
float points[num_points][2];
al_calculate_arc(&amp;points[0][0], 2 * sizeof(float), 0, 0, 10, 10, 0, ALLEGRO_PI / 2, 0, num_points);
assert((int)points[0][0] == 10);
assert((int)points[0][1] == 0);
assert((int)points[num_points - 1][0] == 0);
assert((int)points[num_points - 1][1] == 10);
    </pre> </dd>
</dl>
<p>Example with thickness &gt; 0:</p>
<dl> 
 
<dd> <pre>const int num_points = 4;
float points[num_points * 2][2];
al_calculate_arc(&amp;points[0][0], 2 * sizeof(float), 0, 0, 10, 10, 0, ALLEGRO_PI / 2, 2, num_points);
assert((int)points[0][0] == 11);
assert((int)points[0][1] == 0);
assert((int)points[1][0] == 9);
assert((int)points[1][1] == 0);
assert((int)points[(num_points - 1) * 2][0] == 0);
assert((int)points[(num_points - 1) * 2][1] == 11);
assert((int)points[(num_points - 1) * 2 + 1][0] == 0);
assert((int)points[(num_points - 1) * 2 + 1][1] == 9);
    </pre> </dd>
</dl>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>dest - The destination buffer</dd> 
<dt>•</dt> 
<dd>stride - Distance (in bytes) between starts of successive pairs of points</dd> 
<dt>•</dt> 
<dd>cx, cy - Center of the arc</dd> 
<dt>•</dt> 
<dd>rx, ry - Radii of the arc</dd> 
<dt>•</dt> 
<dd>start_theta - The initial angle from which the arc is calculated in radians</dd> 
<dt>•</dt> 
<dd>delta_theta - Angular span of the arc in radians (pass a negative number to switch direction)</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the arc</dd> 
<dt>•</dt> 
<dd>num_points - The number of points to calculate</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_arc(3alleg5), al_calculate_spline(3alleg5), al_calculate_ribbon(3alleg5)</p>
