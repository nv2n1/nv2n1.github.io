---
title: "al_draw_polyline(3)"
name: "al_draw_polyline"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_polyline/"
description: "al_draw_polyline – Allegro 5 API"
---

<p>al_draw_polyline – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_polyline(const float* vertices, int vertex_stride,
   int vertex_count, int join_style, int cap_style,
   ALLEGRO_COLOR color, float thickness, float miter_limit)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draw a series of line segments.</p>
<dl> 
<dt>•</dt> 
<dd>vertices - Interleaved array of (x, y) vertex coordinates</dd> 
<dt>•</dt> 
<dd>vertex_stride - the number of bytes between pairs of vertices (the stride)</dd> 
<dt>•</dt> 
<dd>vertex_count - Number of vertices in the array</dd> 
<dt>•</dt> 
<dd>join_style - Member of ALLEGRO_LINE_JOIN(3alleg5) specifying how to render the joins between line segments</dd> 
<dt>•</dt> 
<dd>cap_style - Member of ALLEGRO_LINE_CAP(3alleg5) specifying how to render the end caps</dd> 
<dt>•</dt> 
<dd>color - Color of the line</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the line, pass &lt;= 0 to draw hairline lines</dd> 
<dt>•</dt> 
<dd>miter_limit - Parameter for miter join style</dd>
</dl>
<p>The stride is normally 2 * sizeof(float) but may be more if the vertex coordinates are in an array of some structure type, e.g.</p>
<dl> 
 
<dd> <pre>struct VertexInfo {
   float x;
   float y;
   int id;
};
void my_draw(struct VertexInfo verts[], int vertex_count, ALLEGRO_COLOR c)
{
   al_draw_polyline((float *)verts, sizeof(VertexInfo), vertex_count,
      ALLEGRO_LINE_JOIN_NONE, ALLEGRO_LINE_CAP_NONE, c, 1.0, 1.0);
}
    </pre> </dd>
</dl>
<p>The stride may also be negative if the vertices are stored in reverse order.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_polygon(3alleg5), ALLEGRO_LINE_JOIN(3alleg5), ALLEGRO_LINE_CAP(3alleg5)</p>
