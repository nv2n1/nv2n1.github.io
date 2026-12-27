---
title: "xcb_poly_fill_rectangle_checked(3)"
name: "xcb_poly_fill_rectangle_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_poly_fill_rectangle_checked/"
description: "xcb_poly_fill_rectangle – Fills rectangles"
---

<p>xcb_poly_fill_rectangle – Fills rectangles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_poly_fill_rectangle(xcb_connection_t *conn, xcb_drawable_t drawable, xcb_gcontext_t gc, uint32_t rectangles_len, const xcb_rectangle_t *rectangles);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>The drawable (Window or Pixmap) to draw on.</dd> 
<dt><i>gc</i></dt> 
<dd>The graphics context to use. <p>The following graphics context components are used: function, plane-mask, fill-style, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask.</p> <p>The following graphics context mode-dependent components are used: foreground, background, tile, stipple, tile-stipple-x-origin, and tile-stipple-y-origin.</p> </dd> 
<dt><i>rectangles_len</i></dt> 
<dd>The number of <i>xcb_rectangle_t</i> structures in <i>rectangles</i>.</dd> 
<dt><i>rectangles</i></dt> 
<dd>The rectangles to fill.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Fills the specified rectangle(s) in the order listed in the array. For any given rectangle, each pixel is not drawn more than once. If rectangles intersect, the intersecting pixels are drawn multiple times.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_poly_fill_rectangle_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_drawable_error_t</i></dt> 
<dd>The specified <i>drawable</i> (Window or Pixmap) does not exist.</dd> 
<dt><i>xcb_g_context_error_t</i></dt> 
<dd>The specified graphics context does not exist.</dd> 
<dt><i>xcb_match_error_t</i></dt> 
<dd>TODO: reasons?</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
