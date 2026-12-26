---
title: "xcb_copy_area_checked(3)"
name: "xcb_copy_area_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_copy_area_checked/"
description: "xcb_copy_area – copy areas"
---

<p>xcb_copy_area – copy areas</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_copy_area(xcb_connection_t *conn, xcb_drawable_t src_drawable, xcb_drawable_t dst_drawable, xcb_gcontext_t gc, int16_t src_x, int16_t src_y, int16_t dst_x, int16_t dst_y, uint16_t width, uint16_t height);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>src_drawable</i></dt> 
<dd>The source drawable (Window or Pixmap).</dd> 
<dt><i>dst_drawable</i></dt> 
<dd>The destination drawable (Window or Pixmap).</dd> 
<dt><i>gc</i></dt> 
<dd>The graphics context to use.</dd> 
<dt><i>src_x</i></dt> 
<dd>The source X coordinate.</dd> 
<dt><i>src_y</i></dt> 
<dd>The source Y coordinate.</dd> 
<dt><i>dst_x</i></dt> 
<dd>The destination X coordinate.</dd> 
<dt><i>dst_y</i></dt> 
<dd>The destination Y coordinate.</dd> 
<dt><i>width</i></dt> 
<dd>The width of the area to copy (in pixels).</dd> 
<dt><i>height</i></dt> 
<dd>The height of the area to copy (in pixels).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Copies the specified rectangle from <i>src_drawable</i> to <i>dst_drawable</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_copy_area_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_drawable_error_t</i></dt> 
<dd>The specified <i>drawable</i> (Window or Pixmap) does not exist.</dd> 
<dt><i>xcb_g_context_error_t</i></dt> 
<dd>The specified graphics context does not exist.</dd> 
<dt><i>xcb_match_error_t</i></dt> 
<dd><i>src_drawable</i> has a different root or depth than <i>dst_drawable</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
