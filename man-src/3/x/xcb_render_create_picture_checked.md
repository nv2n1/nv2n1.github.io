---
title: "xcb_render_create_picture_checked(3)"
name: "xcb_render_create_picture_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_render_create_picture_checked/"
description: "xcb_render_create_picture -"
---

<p>xcb_render_create_picture -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/render.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_render_create_picture(xcb_connection_t *conn, xcb_render_picture_t pid, xcb_drawable_t drawable, xcb_render_pictformat_t format, uint32_t value_mask, const void *value_list);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>pid</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>format</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>value_mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>value_list</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_render_create_picture_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from render.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
