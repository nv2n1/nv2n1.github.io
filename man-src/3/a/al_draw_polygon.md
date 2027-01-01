---
title: "al_draw_polygon(3)"
name: "al_draw_polygon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_polygon/"
description: "al_draw_polygon – Allegro 5 API"
---

<p>al_draw_polygon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_polygon(const float *vertices, int vertex_count,
   int join_style, ALLEGRO_COLOR color, float thickness, float miter_limit)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draw an unfilled polygon. This is the same as passing ALLEGRO_LINE_CAP_CLOSED to al_draw_polyline(3alleg5).</p>
<dl> 
<dt>•</dt> 
<dd>vertex - Interleaved array of (x, y) vertex coordinates</dd> 
<dt>•</dt> 
<dd>vertex_count - Number of vertices in the array</dd> 
<dt>•</dt> 
<dd>join_style - Member of ALLEGRO_LINE_JOIN(3alleg5) specifying how to render the joins between line segments</dd> 
<dt>•</dt> 
<dd>color - Color of the line</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the line, pass &lt;= 0 to draw hairline lines</dd> 
<dt>•</dt> 
<dd>miter_limit - Parameter for miter join style</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_filled_polygon(3alleg5), al_draw_polyline(3alleg5), ALLEGRO_LINE_JOIN(3alleg5)</p>
