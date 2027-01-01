---
title: "caca_get_canvas_height(3)"
name: "caca_get_canvas_height"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_get_canvas_height/"
description: "libcaca – libcaca basic functions"
---

<p>libcaca – libcaca basic functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca canvas drawing</p><h3>Functions</h3><pre><code>__extern caca_canvas_t * caca_create_canvas (int, int)
Initialise a libcaca canvas. __extern int caca_manage_canvas (caca_canvas_t *, int(*)(void *), void *)
Manage a canvas. __extern int caca_unmanage_canvas (caca_canvas_t *, int(*)(void *), void *)
unmanage a canvas. __extern int caca_set_canvas_size (caca_canvas_t *, int, int)
Resize a canvas. __extern int caca_get_canvas_width (caca_canvas_t const *)
Get the canvas width. __extern int caca_get_canvas_height (caca_canvas_t const *)
Get the canvas height. __extern uint32_t const * caca_get_canvas_chars (caca_canvas_t const *)
Get the canvas character array. __extern uint32_t const * caca_get_canvas_attrs (caca_canvas_t const *)
Get the canvas attribute array. __extern int caca_free_canvas (caca_canvas_t *)
Free a libcaca canvas. __extern int caca_rand (int, int)
__extern char const * caca_get_version (void)
Return the libcaca version.</code></pre><h2>Detailed Description</h2>
<p>These functions provide the basic <i>libcaca</i> routines for library initialisation, system information retrieval and configuration.</p> <h2>Function Documentation</h2> <h3>__extern <b>caca_canvas_t</b> * caca_create_canvas (int width, int height)</h3>
<p>Initialise internal <i>libcaca</i> structures and the backend that will be used for subsequent graphical operations. It must be the first <i>libcaca</i> function to be called in a function. <b>caca_free_canvas()</b> should be called at the end of the program to free all allocated resources.</p>

<p>Both the cursor and the canvas' handle are initialised at the top-left corner.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Specified width or height is invalid.</li> <li>EOVERFLOW Specified width and height overflowed.</li> <li>ENOMEM Not enough memory for the requested canvas size.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>width</i> The desired canvas width
<br/>
<i>height</i> The desired canvas height</p>
<p><b>Returns</b></p>
<p>A libcaca canvas handle upon success, NULL if an error occurred.</p>
<p>References <b>CACA_DEFAULT</b>, <b>caca_set_color_ansi()</b>, and <b>CACA_TRANSPARENT</b>.</p>
<p>Referenced by <b>caca_conio_movetext()</b>, <b>caca_create_display_with_driver()</b>, <b>caca_export_area_to_memory()</b>, <b>caca_import_area_from_file()</b>, <b>caca_import_area_from_memory()</b>, and <b>caca_set_canvas_boundaries()</b>.</p> <h3>__extern int caca_manage_canvas (<b>caca_canvas_t</b> * cv, int(* callback )(void *), void * p)</h3>
<p>Lock a canvas to prevent it from being resized. If non-NULL, the <i>callback</i> function pointer will be called upon each <i>caca_set_canvas_size</i> call and if the returned value is zero, the canvas resize request will be denied.</p>

<p>This function is only useful for display drivers such as the <i>libcaca</i> library.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EBUSY The canvas is already being managed.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.
<br/>
<i>callback</i> An optional callback function pointer.
<br/>
<i>p</i> The argument to be passed to <i>callback</i>.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_create_display_with_driver()</b>.</p> <h3>__extern int caca_unmanage_canvas (<b>caca_canvas_t</b> * cv, int(* callback )(void *), void * p)</h3>
<p>unlock a canvas previously locked by <b>caca_manage_canvas()</b>. for safety reasons, the callback and callback data arguments must be the same as for the <b>caca_manage_canvas()</b> call.</p>

<p>this function is only useful for display drivers such as the <i>libcaca</i> library.</p>

<p>if an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>einval the canvas is not managed, or the callback arguments do not match.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> a libcaca canvas.
<br/>
<i>callback</i> the <i>callback</i> argument previously passed to <b>caca_manage_canvas()</b>.
<br/>
<i>p</i> the <i>p</i> argument previously passed to <b>caca_manage_canvas()</b>.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_create_display_with_driver()</b>, and <b>caca_free_display()</b>.</p> <h3>__extern int caca_set_canvas_size (<b>caca_canvas_t</b> * cv, int width, int height)</h3>
<p>Set the canvas' width and height, in character cells.</p>

<p>The contents of the canvas are preserved to the extent of the new canvas size. Newly allocated character cells at the right and/or at the bottom of the canvas are filled with spaces.</p>

<p>If as a result of the resize the cursor coordinates fall outside the new canvas boundaries, they are readjusted. For instance, if the current X cursor coordinate is 11 and the requested width is 10, the new X cursor coordinate will be 10.</p>

<p>It is an error to try to resize the canvas if an output driver has been attached to the canvas using <b>caca_create_display()</b>. You need to remove the output driver using <b>caca_free_display()</b> before you can change the canvas size again. However, the caca output driver can cause a canvas resize through user interaction. See the <b>caca_event()</b> documentation for more about this.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Specified width or height is invalid.</li> <li>EOVERFLOW Specified width and height overflowed.</li> <li>EBUSY The canvas is in use by a display driver and cannot be resized.</li> <li>ENOMEM Not enough memory for the requested canvas size. If this happens, the canvas handle becomes invalid and should not be used.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.
<br/>
<i>width</i> The desired canvas width.
<br/>
<i>height</i> The desired canvas height.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_canvas_set_figfont()</b>, <b>caca_flush_figlet()</b>, and <b>caca_put_figchar()</b>.</p> <h3>__extern int caca_get_canvas_width (<b>caca_canvas_t</b> const * cv)</h3>
<p>Return the current canvas' width, in character cells.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The canvas width.</p>
<p>Referenced by <b>caca_conio_clreol()</b>, <b>caca_conio_movetext()</b>, and <b>caca_get_mouse_x()</b>.</p> <h3>__extern int caca_get_canvas_height (<b>caca_canvas_t</b> const * cv)</h3>
<p>Returns the current canvas' height, in character cells.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The canvas height.</p>
<p>Referenced by <b>caca_flush_figlet()</b>, and <b>caca_get_mouse_y()</b>.</p> <h3>__extern uint32_t const * caca_get_canvas_chars (<b>caca_canvas_t</b> const * cv)</h3>
<p>Return the current canvas' internal character array. The array elements consist in native endian 32-bit Unicode values as returned by <b>caca_get_char()</b>.</p>

<p>This function is probably only useful for <i>libcaca</i> 's internal display drivers.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The canvas character array.</p> <h3>__extern uint32_t const * caca_get_canvas_attrs (<b>caca_canvas_t</b> const * cv)</h3>
<p>Returns the current canvas' internal attribute array. The array elements consist in native endian 32-bit attribute values as returned by <b>caca_get_attr()</b>.</p>

<p>This function is probably only useful for <i>libcaca</i> 's internal display drivers.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The canvas attribute array.</p> <h3>__extern int caca_free_canvas (<b>caca_canvas_t</b> * cv)</h3>
<p>Free all resources allocated by <b>caca_create_canvas()</b>. The canvas pointer becomes invalid and must no longer be used unless a new call to <b>caca_create_canvas()</b> is made.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EBUSY The canvas is in use by a display driver and cannot be freed.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_canvas_set_figfont()</b>.</p>
<p>Referenced by <b>caca_canvas_set_figfont()</b>, <b>caca_create_display_with_driver()</b>, <b>caca_export_area_to_memory()</b>, <b>caca_free_display()</b>, <b>caca_import_area_from_file()</b>, and <b>caca_import_area_from_memory()</b>.</p> <h3>__extern char const * caca_get_version (void )</h3>
<p>Return a read-only string with the <i>libcaca</i> version information.</p>

<p>This function never fails.</p>

<p><b>Returns</b></p>
<p>The <i>libcaca</i> version information.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
