---
title: "xcb_render_add_glyphs_checked(3)"
name: "xcb_render_add_glyphs_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_render_add_glyphs_checked/"
description: "xcb_render_add_glyphs -"
---

<p>xcb_render_add_glyphs -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/render.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_render_add_glyphs(xcb_connection_t *conn, xcb_render_glyphset_t glyphset, uint32_t glyphs_len, const uint32_t *glyphids, const xcb_render_glyphinfo_t *glyphs, uint32_t data_len, const uint8_t *data);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>glyphset</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>glyphs_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>glyphids</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>glyphs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>data_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>data</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_render_add_glyphs_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from render.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
