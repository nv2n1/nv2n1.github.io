---
title: "xcb_render_create_radial_gradient_checked(3)"
name: "xcb_render_create_radial_gradient_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_render_create_radial_gradient_checked/"
description: "xcb_render_create_radial_gradient -"
---

<p>xcb_render_create_radial_gradient -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/render.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_render_create_radial_gradient(xcb_connection_t *conn, xcb_render_picture_t picture, xcb_render_pointfix_t inner, xcb_render_pointfix_t outer, xcb_render_fixed_t inner_radius, xcb_render_fixed_t outer_radius, uint32_t num_stops, const xcb_render_fixed_t *stops, const xcb_render_color_t *colors);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>picture</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>inner</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>outer</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>inner_radius</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>outer_radius</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_stops</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>stops</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>colors</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_render_create_radial_gradient_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from render.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
