---
title: "xcb_render_trapezoids_checked(3)"
name: "xcb_render_trapezoids_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_render_trapezoids_checked/"
description: "xcb_render_trapezoids -"
---

<p>xcb_render_trapezoids -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/render.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_render_trapezoids(xcb_connection_t *conn, uint8_t op, xcb_render_picture_t src, xcb_render_picture_t dst, xcb_render_pictformat_t mask_format, int16_t src_x, int16_t src_y, uint32_t traps_len, const xcb_render_trapezoid_t *traps);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>op</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dst</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask_format</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>traps_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>traps</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_render_trapezoids_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from render.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
