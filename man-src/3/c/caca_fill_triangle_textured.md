---
title: "caca_fill_triangle_textured(3)"
name: "caca_fill_triangle_textured"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_fill_triangle_textured/"
description: "caca_primitives – libcaca primitives drawing"
---

<p>caca_primitives – libcaca primitives drawing</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca canvas frame handling</p><h3>Functions</h3><pre><code>__extern int caca_draw_line (caca_canvas_t *, int, int, int, int, uint32_t)
Draw a line on the canvas using the given character. __extern int caca_draw_polyline (caca_canvas_t *, int const x[], int const y[], int, uint32_t)
Draw a polyline. __extern int caca_draw_thin_line (caca_canvas_t *, int, int, int, int)
Draw a thin line on the canvas, using ASCII art. __extern int caca_draw_thin_polyline (caca_canvas_t *, int const x[], int const y[], int)
Draw an ASCII art thin polyline. __extern int caca_draw_circle (caca_canvas_t *, int, int, int, uint32_t)
Draw a circle on the canvas using the given character. __extern int caca_draw_ellipse (caca_canvas_t *, int, int, int, int, uint32_t)
Draw an ellipse on the canvas using the given character. __extern int caca_draw_thin_ellipse (caca_canvas_t *, int, int, int, int)
Draw a thin ellipse on the canvas. __extern int caca_fill_ellipse (caca_canvas_t *, int, int, int, int, uint32_t)
Fill an ellipse on the canvas using the given character. __extern int caca_draw_box (caca_canvas_t *, int, int, int, int, uint32_t)
Draw a box on the canvas using the given character. __extern int caca_draw_thin_box (caca_canvas_t *, int, int, int, int)
Draw a thin box on the canvas. __extern int caca_draw_cp437_box (caca_canvas_t *, int, int, int, int)
Draw a box on the canvas using CP437 characters. __extern int caca_fill_box (caca_canvas_t *, int, int, int, int, uint32_t)
Fill a box on the canvas using the given character. __extern int caca_draw_triangle (caca_canvas_t *, int, int, int, int, int, int, uint32_t)
Draw a triangle on the canvas using the given character. __extern int caca_draw_thin_triangle (caca_canvas_t *, int, int, int, int, int, int)
Draw a thin triangle on the canvas. __extern int caca_fill_triangle (caca_canvas_t *, int, int, int, int, int, int, uint32_t)
Fill a triangle on the canvas using the given character. __extern int caca_fill_triangle_textured (caca_canvas_t *cv, int coords[6], caca_canvas_t *tex, float uv[6])
Fill a triangle on the canvas using an arbitrary-sized texture.</code></pre><h2>Detailed Description</h2>
<p>These functions provide routines for primitive drawing, such as lines, boxes, triangles and ellipses.</p> <h2>Function Documentation</h2> <h3>__extern int caca_draw_line (<b>caca_canvas_t</b> * cv, int x1, int y1, int x2, int y2, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x1</i> X coordinate of the first point.
<br/>
<i>y1</i> Y coordinate of the first point.
<br/>
<i>x2</i> X coordinate of the second point.
<br/>
<i>y2</i> Y coordinate of the second point.
<br/>
<i>ch</i> UTF-32 character to be used to draw the line.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>Referenced by <b>caca_draw_box()</b>, <b>caca_draw_triangle()</b>, and <b>caca_fill_ellipse()</b>.</p> <h3>__extern int caca_draw_polyline (<b>caca_canvas_t</b> * cv, int const x[], int const y[], int n, uint32_t ch)</h3>
<p>Draw a polyline on the canvas using the given character and coordinate arrays. The first and last points are not connected, hence in order to draw a polygon you need to specify the starting point at the end of the list as well.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> Array of X coordinates. Must have n + 1 elements.
<br/>
<i>y</i> Array of Y coordinates. Must have n + 1 elements.
<br/>
<i>n</i> Number of lines to draw.
<br/>
<i>ch</i> UTF-32 character to be used to draw the lines.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_draw_thin_line (<b>caca_canvas_t</b> * cv, int x1, int y1, int x2, int y2)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x1</i> X coordinate of the first point.
<br/>
<i>y1</i> Y coordinate of the first point.
<br/>
<i>x2</i> X coordinate of the second point.
<br/>
<i>y2</i> Y coordinate of the second point.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>Referenced by <b>caca_draw_thin_triangle()</b>.</p> <h3>__extern int caca_draw_thin_polyline (<b>caca_canvas_t</b> * cv, int const x[], int const y[], int n)</h3>
<p>Draw a thin polyline on the canvas using the given coordinate arrays and with ASCII art. The first and last points are not connected, so in order to draw a polygon you need to specify the starting point at the end of the list as well.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> Array of X coordinates. Must have n + 1 elements.
<br/>
<i>y</i> Array of Y coordinates. Must have n + 1 elements.
<br/>
<i>n</i> Number of lines to draw.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_draw_circle (<b>caca_canvas_t</b> * cv, int x, int y, int r, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> Center X coordinate.
<br/>
<i>y</i> Center Y coordinate.
<br/>
<i>r</i> Circle radius.
<br/>
<i>ch</i> UTF-32 character to be used to draw the circle outline.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_draw_ellipse (<b>caca_canvas_t</b> * cv, int xo, int yo, int a, int b, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>xo</i> Center X coordinate.
<br/>
<i>yo</i> Center Y coordinate.
<br/>
<i>a</i> Ellipse X radius.
<br/>
<i>b</i> Ellipse Y radius.
<br/>
<i>ch</i> UTF-32 character to be used to draw the ellipse outline.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_draw_thin_ellipse (<b>caca_canvas_t</b> * cv, int xo, int yo, int a, int b)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>xo</i> Center X coordinate.
<br/>
<i>yo</i> Center Y coordinate.
<br/>
<i>a</i> Ellipse X radius.
<br/>
<i>b</i> Ellipse Y radius.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_fill_ellipse (<b>caca_canvas_t</b> * cv, int xo, int yo, int a, int b, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>xo</i> Center X coordinate.
<br/>
<i>yo</i> Center Y coordinate.
<br/>
<i>a</i> Ellipse X radius.
<br/>
<i>b</i> Ellipse Y radius.
<br/>
<i>ch</i> UTF-32 character to be used to fill the ellipse.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_draw_line()</b>.</p> <h3>__extern int caca_draw_box (<b>caca_canvas_t</b> * cv, int x, int y, int w, int h, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate of the upper-left corner of the box.
<br/>
<i>y</i> Y coordinate of the upper-left corner of the box.
<br/>
<i>w</i> Width of the box.
<br/>
<i>h</i> Height of the box.
<br/>
<i>ch</i> UTF-32 character to be used to draw the box.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_draw_line()</b>.</p> <h3>__extern int caca_draw_thin_box (<b>caca_canvas_t</b> * cv, int x, int y, int w, int h)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate of the upper-left corner of the box.
<br/>
<i>y</i> Y coordinate of the upper-left corner of the box.
<br/>
<i>w</i> Width of the box.
<br/>
<i>h</i> Height of the box.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_draw_cp437_box (<b>caca_canvas_t</b> * cv, int x, int y, int w, int h)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate of the upper-left corner of the box.
<br/>
<i>y</i> Y coordinate of the upper-left corner of the box.
<br/>
<i>w</i> Width of the box.
<br/>
<i>h</i> Height of the box.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_fill_box (<b>caca_canvas_t</b> * cv, int x, int y, int w, int h, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate of the upper-left corner of the box.
<br/>
<i>y</i> Y coordinate of the upper-left corner of the box.
<br/>
<i>w</i> Width of the box.
<br/>
<i>h</i> Height of the box.
<br/>
<i>ch</i> UTF-32 character to be used to draw the box.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>, and <b>caca_put_char()</b>.</p>
<p>Referenced by <b>caca_conio_clreol()</b>.</p> <h3>__extern int caca_draw_triangle (<b>caca_canvas_t</b> * cv, int x1, int y1, int x2, int y2, int x3, int y3, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x1</i> X coordinate of the first point.
<br/>
<i>y1</i> Y coordinate of the first point.
<br/>
<i>x2</i> X coordinate of the second point.
<br/>
<i>y2</i> Y coordinate of the second point.
<br/>
<i>x3</i> X coordinate of the third point.
<br/>
<i>y3</i> Y coordinate of the third point.
<br/>
<i>ch</i> UTF-32 character to be used to draw the triangle outline.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_draw_line()</b>.</p> <h3>__extern int caca_draw_thin_triangle (<b>caca_canvas_t</b> * cv, int x1, int y1, int x2, int y2, int x3, int y3)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x1</i> X coordinate of the first point.
<br/>
<i>y1</i> Y coordinate of the first point.
<br/>
<i>x2</i> X coordinate of the second point.
<br/>
<i>y2</i> Y coordinate of the second point.
<br/>
<i>x3</i> X coordinate of the third point.
<br/>
<i>y3</i> Y coordinate of the third point.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_draw_thin_line()</b>.</p> <h3>__extern int caca_fill_triangle (<b>caca_canvas_t</b> * cv, int x1, int y1, int x2, int y2, int x3, int y3, uint32_t ch)</h3>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>x1</i> X coordinate of the first point.
<br/>
<i>y1</i> Y coordinate of the first point.
<br/>
<i>x2</i> X coordinate of the second point.
<br/>
<i>y2</i> Y coordinate of the second point.
<br/>
<i>x3</i> X coordinate of the third point.
<br/>
<i>y3</i> Y coordinate of the third point.
<br/>
<i>ch</i> UTF-32 character to be used to fill the triangle.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_fill_triangle()</b>, and <b>caca_put_char()</b>.</p>
<p>Referenced by <b>caca_fill_triangle()</b>.</p> <h3>__extern int caca_fill_triangle_textured (<b>caca_canvas_t</b> * cv, int coords[6], <b>caca_canvas_t</b> * tex, float uv[6])</h3>
<p>This function fails if one or both the canvas are missing</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The handle to the libcaca canvas.
<br/>
<i>coords</i> The coordinates of the triangle (3{x,y})
<br/>
<i>tex</i> The handle of the canvas texture.
<br/>
<i>uv</i> The coordinates of the texture (3{u,v})</p>
<p><b>Returns</b></p>
<p>This function return 0 if ok, -1 if canvas or texture are missing.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
