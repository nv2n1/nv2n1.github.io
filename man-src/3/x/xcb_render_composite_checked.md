---
title: "xcb_render_composite_checked(3)"
name: "xcb_render_composite_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_render_composite_checked/"
description: "xcb_render_composite -"
---

<p>xcb_render_composite -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/render.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_render_composite(xcb_connection_t *conn, uint8_t op, xcb_render_picture_t src, xcb_render_picture_t mask, xcb_render_picture_t dst, int16_t src_x, int16_t src_y, int16_t mask_x, int16_t mask_y, int16_t dst_x, int16_t dst_y, uint16_t width, uint16_t height);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>op</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dst</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dst_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dst_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_render_composite_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from render.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
