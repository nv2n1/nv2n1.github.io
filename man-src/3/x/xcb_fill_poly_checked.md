---
title: "xcb_fill_poly_checked(3)"
name: "xcb_fill_poly_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_fill_poly_checked/"
description: "xcb_fill_poly -"
---

<p>xcb_fill_poly -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_fill_poly(xcb_connection_t *conn, xcb_drawable_t drawable, xcb_gcontext_t gc, uint8_t shape, uint8_t coordinate_mode, uint32_t points_len, const xcb_point_t *points);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>gc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>shape</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_POLY_SHAPE_COMPLEX</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_POLY_SHAPE_NONCONVEX</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_POLY_SHAPE_CONVEX</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>
<dl> 
<dt><i>coordinate_mode</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_COORD_MODE_ORIGIN</i></dt> 
<dd>Treats all coordinates as relative to the origin.</dd> 
<dt><i>XCB_COORD_MODE_PREVIOUS</i></dt> 
<dd>Treats all coordinates after the first as relative to the previous coordinate.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>
<dl> 
<dt><i>points_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>points</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_fill_poly_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
