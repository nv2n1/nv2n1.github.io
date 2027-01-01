---
title: "al_draw_soft_triangle(3)"
name: "al_draw_soft_triangle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_soft_triangle/"
description: "al_draw_soft_triangle – Allegro 5 API"
---

<p>al_draw_soft_triangle – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_soft_triangle(
   ALLEGRO_VERTEX* v1, ALLEGRO_VERTEX* v2, ALLEGRO_VERTEX* v3, uintptr_t state,
   void (*init)(uintptr_t, ALLEGRO_VERTEX*, ALLEGRO_VERTEX*, ALLEGRO_VERTEX*),
   void (*first)(uintptr_t, int, int, int, int),
   void (*step)(uintptr_t, int),
   void (*draw)(uintptr_t, int, int, int))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a triangle using the software rasterizer and user supplied pixel functions. For help in understanding what these functions do, see the implementation of the various shading routines in addons/primitives/tri_soft.c. The triangle is drawn in two segments, from top to bottom. The segments are deliniated by the vertically middle vertex of the triangle. One of the two segments may be absent if two vertices are horizontally collinear.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>v1, v2, v3 - The three vertices of the triangle</dd> 
<dt>•</dt> 
<dd>state - A pointer to a user supplied struct, this struct will be passed to all the pixel functions</dd> 
<dt>•</dt> 
<dd>init - Called once per call before any drawing is done. The three points passed to it may be altered by clipping.</dd> 
<dt>•</dt> 
<dd>first - Called twice per call, once per triangle segment. It is passed 4 parameters, the first two are the coordinates of the initial pixel drawn in the segment. The second two are the left minor and the left major steps, respectively. They represent the sizes of two steps taken by the rasterizer as it walks on the left side of the triangle. From then on, each step will either be classified as a minor or a major step, corresponding to the above values.</dd> 
<dt>•</dt> 
<dd>step - Called once per scanline. The last parameter is set to 1 if the step is a minor step, and 0 if it is a major step.</dd> 
<dt>•</dt> 
<dd>draw - Called once per scanline. The function is expected to draw the scanline starting with a point specified by the first two parameters (corresponding to x and y values) going to the right until it reaches the value of the third parameter (the x value of the end point). All coordinates are inclusive.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_triangle(3alleg5)</p>
