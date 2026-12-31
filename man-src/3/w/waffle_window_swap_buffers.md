---
title: "waffle_window_swap_buffers(3)"
name: "waffle_window_swap_buffers"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_window_swap_buffers/"
description: "waffle_window, waffle_window_create, waffle_window_destroy, waffle_window_show, waffle_window_swap_buffers, waffle_window_get_native – class waffle_window"
---

<p>waffle_window, waffle_window_create, waffle_window_destroy, waffle_window_show, waffle_window_swap_buffers, waffle_window_get_native – class waffle_window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
struct waffle_window;
      
struct waffle_window* waffle_window_create(struct waffle_window *config, int32_t width, int32_t height);
struct waffle_window* waffle_window_create2(struct waffle_window *config, const intptr_t attrib_list[]);
bool waffle_window_destroy(struct waffle_window *self);
bool waffle_window_show(struct waffle_window *self);
bool waffle_window_swap_buffers(struct waffle_window *self);
union waffle_native_window* waffle_window_get_native(struct waffle_window *self);</code></pre><h2>DESCRIPTION</h2>
<p><b>struct waffle_window</b></p>
<p>An opaque type.</p>
<p><b>waffle_window_create()</b></p>
<p>Create a window with the properties specified by <i>config</i>.</p><p>If the platform allows, the window is not displayed onto the screen after creation. To display the window, call <b>waffle_window_show()</b>.</p> <p><b>waffle_window_create2()</b></p>
<p>Feature test macro: WAFFLE_API_VERSION &gt;= 0x0106. (See <b><a href="/docs/linux/man/7-waffle_feature_test_macros/">waffle_feature_test_macros</a></b>(7)).</p><p>Create a window with the properties specified by <i>config</i> and <i>attrib_list</i>. <i>attrib_list</i> must specify the window size either with the attributes <b>WAFFLE_WINDOW_WIDTH</b> and <b>WAFFLE_WINDOW_HEIGHT</b> having positive values &lt;= <b>INT32_MAX</b>, or with the attribute <b>WAFFLE_WINDOW_FULLSCREEN</b> equal to <a href="/docs/linux/man/1-true/">true</a>(1).</p> <p><b>waffle_window_destroy()</b></p>
<p>Destroy the window and release its memory.</p>
<p><b>waffle_window_show()</b></p>
<p>Show the window on the display. If the window is already shown, or if the native platform does not support showing windows (such as GBM), then do nothing and returns true.</p>
<p><b>waffle_window_swap_buffers()</b></p>
<p>If the window is double-buffered, then implicitly call <b>glFlush()</b> and post the contents of the back buffer to the front buffer. If the window is front-buffered, then do nothing. For platform-specific details of swap semantics, see the specification for the relevant native platform: the <b>GLX 1.4 Specification</b>[1], the <b>EGL 1.4 Specification</b>[2], or the <b>CGL Reference</b>[3].</p>
<p><b>waffle_window_get_native()</b></p>
<p>Get the window's underlying native objects. Use <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to deallocate the returned pointer. See <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3) for the definition of <b>union waffle_native_window</b>.</p> <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p>No errors are specific to the <b>waffle_window</b> functions.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GLX 1.4 Specification</dd>
</dl>
<p>http://www.opengl.org/registry/doc/glx1.4.pdf</p>
<dl> 
<dt> 2.</dt> 
<dd>EGL 1.4 Specification</dd>
</dl>
<p>http://www.khronos.org/registry/egl/specs/eglspec.1.4.20110406.pdf</p>
<dl> 
<dt> 3.</dt> 
<dd>CGL Reference</dd>
</dl>
<p>https://developer.apple.com/library/mac/#documentation/graphicsimaging/reference/CGL_OpenGL/Reference/reference.html</p>
