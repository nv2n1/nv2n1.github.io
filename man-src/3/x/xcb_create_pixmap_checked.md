---
title: "xcb_create_pixmap_checked(3)"
name: "xcb_create_pixmap_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_create_pixmap_checked/"
description: "xcb_create_pixmap – Creates a pixmap"
---

<p>xcb_create_pixmap – Creates a pixmap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_create_pixmap(xcb_connection_t *conn, uint8_t depth, xcb_pixmap_t pid, xcb_drawable_t drawable, uint16_t width, uint16_t height);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>depth</i></dt> 
<dd>TODO</dd> 
<dt><i>pid</i></dt> 
<dd>The ID with which you will refer to the new pixmap, created by <i>xcb_generate_id</i>.</dd> 
<dt><i>drawable</i></dt> 
<dd>Drawable to get the screen from.</dd> 
<dt><i>width</i></dt> 
<dd>The width of the new pixmap.</dd> 
<dt><i>height</i></dt> 
<dd>The height of the new pixmap.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a pixmap. The pixmap can only be used on the same screen as <i>drawable</i> is on and only with drawables of the same <i>depth</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_create_pixmap_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_alloc_error_t</i></dt> 
<dd>The X server could not allocate the requested resources (no memory?).</dd> 
<dt><i>xcb_drawable_error_t</i></dt> 
<dd>The specified <i>drawable</i> (Window or Pixmap) does not exist.</dd> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>TODO: reasons?</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b>xcb_generate_id</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
