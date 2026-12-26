---
title: "xcb_create_gc_checked(3)"
name: "xcb_create_gc_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_create_gc_checked/"
description: "xcb_create_gc – Creates a graphics context"
---

<p>xcb_create_gc – Creates a graphics context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_create_gc(xcb_connection_t *conn, xcb_gcontext_t cid, xcb_drawable_t drawable, uint32_t value_mask, const void *value_list);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>cid</i></dt> 
<dd>The ID with which you will refer to the graphics context, created by <i>xcb_generate_id</i>.</dd> 
<dt><i>drawable</i></dt> 
<dd>Drawable to get the root/depth from.</dd> 
<dt><i>value_mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>value_list</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a graphics context. The graphics context can be used with any drawable that has the same root and depth as the specified drawable.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_create_gc_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_alloc_error_t</i></dt> 
<dd>The X server could not allocate the requested resources (no memory?).</dd> 
<dt><i>xcb_drawable_error_t</i></dt> 
<dd>The specified <i>drawable</i> (Window or Pixmap) does not exist.</dd> 
<dt><i>xcb_font_error_t</i></dt> 
<dd>TODO: reasons?</dd> 
<dt><i>xcb_match_error_t</i></dt> 
<dd>TODO: reasons?</dd> 
<dt><i>xcb_pixmap_error_t</i></dt> 
<dd>TODO: reasons?</dd> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>TODO: reasons?</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b>xcb_generate_id</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
