---
title: "caca_clear_dirty_rect_list(3)"
name: "caca_clear_dirty_rect_list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_clear_dirty_rect_list/"
description: "caca_dirty – libcaca dirty rectangle manipulation"
---

<p>caca_dirty – libcaca dirty rectangle manipulation</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca canvas transformation</p><h3>Functions</h3><pre><code>__extern int caca_disable_dirty_rect (caca_canvas_t *)
Disable dirty rectangles. __extern int caca_enable_dirty_rect (caca_canvas_t *)
Enable dirty rectangles. __extern int caca_get_dirty_rect_count (caca_canvas_t *)
Get the number of dirty rectangles in the canvas. __extern int caca_get_dirty_rect (caca_canvas_t *, int, int *, int *, int *, int *)
Get a canvas's dirty rectangle. __extern int caca_add_dirty_rect (caca_canvas_t *, int, int, int, int)
Add an area to the canvas's dirty rectangle list. __extern int caca_remove_dirty_rect (caca_canvas_t *, int, int, int, int)
Remove an area from the dirty rectangle list. __extern int caca_clear_dirty_rect_list (caca_canvas_t *)
Clear a canvas's dirty rectangle list.</code></pre><h2>Detailed Description</h2>
<p>These functions manipulate dirty rectangles for optimised blitting.</p> <h2>Function Documentation</h2> <h3>__extern int caca_disable_dirty_rect (<b>caca_canvas_t</b> * cv)</h3>
<p>Disable dirty rectangle handling for all <i>libcaca</i> graphic calls. This is handy when the calling application needs to do slow operations within a known area. Just call <b>caca_add_dirty_rect()</b> afterwards.</p>

<p>This function is recursive. Dirty rectangles are only reenabled when <b>caca_enable_dirty_rect()</b> is called as many times.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_enable_dirty_rect (<b>caca_canvas_t</b> * cv)</h3>
<p>This function can only be called after <b>caca_disable_dirty_rect()</b> was called.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Dirty rectangles were not disabled.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern int caca_get_dirty_rect_count (<b>caca_canvas_t</b> * cv)</h3>
<p>Get the number of dirty rectangles in a canvas. Dirty rectangles are areas that contain cells that have changed since the last reset.</p>

<p>The dirty rectangles are used internally by display drivers to optimise rendering by avoiding to redraw the whole screen. Once the display driver has rendered the canvas, it resets the dirty rectangle list.</p>

<p>Dirty rectangles are guaranteed not to overlap.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The number of dirty rectangles in the given canvas.</p> <h3>__extern int caca_get_dirty_rect (<b>caca_canvas_t</b> * cv, int r, int * x, int * y, int * width, int * height)</h3>
<p>Get the canvas's given dirty rectangle coordinates. The index must be within the dirty rectangle count. See <b>caca_get_dirty_rect_count()</b> for how to compute this count.</p>

<p>If an error occurs, no coordinates are written in the pointer arguments, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Specified rectangle index is out of bounds.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.
<br/>
<i>r</i> The requested rectangle index.
<br/>
<i>x</i> A pointer to an integer where the leftmost edge of the dirty rectangle will be stored.
<br/>
<i>y</i> A pointer to an integer where the topmost edge of the dirty rectangle will be stored.
<br/>
<i>width</i> A pointer to an integer where the width of the dirty rectangle will be stored.
<br/>
<i>height</i> A pointer to an integer where the height of the dirty rectangle will be stored.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern int caca_add_dirty_rect (<b>caca_canvas_t</b> * cv, int x, int y, int width, int height)</h3>
<p>Add an invalidating zone to the canvas's dirty rectangle list. For more information about the dirty rectangles, see <b>caca_get_dirty_rect()</b>.</p>

<p>This function may be useful to force refresh of a given zone of the canvas even if the dirty rectangle tracking indicates that it is unchanged. This may happen if the canvas contents were somewhat directly modified.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Specified rectangle coordinates are out of bounds.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.
<br/>
<i>x</i> The leftmost edge of the additional dirty rectangle.
<br/>
<i>y</i> The topmost edge of the additional dirty rectangle.
<br/>
<i>width</i> The width of the additional dirty rectangle.
<br/>
<i>height</i> The height of the additional dirty rectangle.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_blit()</b>, <b>caca_clear_canvas()</b>, <b>caca_fill_box()</b>, <b>caca_flip()</b>, <b>caca_flop()</b>, <b>caca_free_frame()</b>, <b>caca_invert()</b>, <b>caca_put_attr()</b>, <b>caca_put_char()</b>, <b>caca_rotate_180()</b>, <b>caca_rotate_left()</b>, <b>caca_rotate_right()</b>, <b>caca_set_canvas_boundaries()</b>, <b>caca_set_frame()</b>, <b>caca_stretch_left()</b>, and <b>caca_stretch_right()</b>.</p> <h3>__extern int caca_remove_dirty_rect (<b>caca_canvas_t</b> * cv, int x, int y, int width, int height)</h3>
<p>Mark a cell area in the canvas as not dirty. For more information about the dirty rectangles, see <b>caca_get_dirty_rect()</b>.</p>

<p>Values such that <b>xmin</b> &gt; <b>xmax</b> or <b>ymin</b> &gt; <b>ymax</b> indicate that the dirty rectangle is empty. They will be silently ignored.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Specified rectangle coordinates are out of bounds.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.
<br/>
<i>x</i> The leftmost edge of the clean rectangle.
<br/>
<i>y</i> The topmost edge of the clean rectangle.
<br/>
<i>width</i> The width of the clean rectangle.
<br/>
<i>height</i> The height of the clean rectangle.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern int caca_clear_dirty_rect_list (<b>caca_canvas_t</b> * cv)</h3>
<p>Empty the canvas's dirty rectangle list.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>Referenced by <b>caca_refresh_display()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
