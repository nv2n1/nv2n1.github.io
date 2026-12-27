---
title: "xcb_dri3_pixmap_from_buffers_checked(3)"
name: "xcb_dri3_pixmap_from_buffers_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dri3_pixmap_from_buffers_checked/"
description: "xcb_dri3_pixmap_from_buffers –"
---

<p>xcb_dri3_pixmap_from_buffers –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dri3.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_dri3_pixmap_from_buffers(xcb_connection_t *conn, xcb_pixmap_t pixmap, xcb_window_t window, uint8_t num_buffers, uint16_t width, uint16_t height, uint32_t stride0, uint32_t offset0, uint32_t stride1, uint32_t offset1, uint32_t stride2, uint32_t offset2, uint32_t stride3, uint32_t offset3, uint8_t depth, uint8_t bpp, uint64_t modifier, const int32_t *buffers);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>pixmap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_buffers</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>stride0</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset0</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>stride1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>stride2</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset2</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>stride3</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset3</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>depth</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bpp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>modifier</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>buffers</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_dri3_pixmap_from_buffers_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dri3.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
