---
title: "xcb_shm_create_pixmap_checked(3)"
name: "xcb_shm_create_pixmap_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shm_create_pixmap_checked/"
description: "xcb_shm_create_pixmap – Create a pixmap backed by shared memory."
---

<p>xcb_shm_create_pixmap – Create a pixmap backed by shared memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shm.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_shm_create_pixmap(xcb_connection_t *conn, xcb_pixmap_t pid, xcb_drawable_t drawable, uint16_t width, uint16_t height, uint8_t depth, xcb_shm_seg_t shmseg, uint32_t offset);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>pid</i></dt> 
<dd>A pixmap ID created with xcb_generate_id().</dd> 
<dt><i>drawable</i></dt> 
<dd>The drawable to create the pixmap in.</dd> 
<dt><i>width</i></dt> 
<dd>The width of the pixmap to create. Must be nonzero, or a Value error results.</dd> 
<dt><i>height</i></dt> 
<dd>The height of the pixmap to create. Must be nonzero, or a Value error results.</dd> 
<dt><i>depth</i></dt> 
<dd>The depth of the pixmap to create. Must be nonzero, or a Value error results.</dd> 
<dt><i>shmseg</i></dt> 
<dd>The shared memory segment to use to create the pixmap.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset in the segment to create the pixmap at.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a pixmap backed by shared memory. Writes to the shared memory will be reflected in the contents of the pixmap, and writes to the pixmap will be reflected in the contents of the shared memory.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_shm_create_pixmap_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from shm.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
