---
title: "xcb_shm_put_image_checked(3)"
name: "xcb_shm_put_image_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shm_put_image_checked/"
description: "xcb_shm_put_image – Copy data from the shared memory to the specified drawable."
---

<p>xcb_shm_put_image – Copy data from the shared memory to the specified drawable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shm.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_shm_put_image(xcb_connection_t *conn, xcb_drawable_t drawable, xcb_gcontext_t gc, uint16_t total_width, uint16_t total_height, uint16_t src_x, uint16_t src_y, uint16_t src_width, uint16_t src_height, int16_t dst_x, int16_t dst_y, uint8_t depth, uint8_t format, uint8_t send_event, xcb_shm_seg_t shmseg, uint32_t offset);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>The drawable to draw to.</dd> 
<dt><i>gc</i></dt> 
<dd>The graphics context to use.</dd> 
<dt><i>total_width</i></dt> 
<dd>The total width of the source image.</dd> 
<dt><i>total_height</i></dt> 
<dd>The total height of the source image.</dd> 
<dt><i>src_x</i></dt> 
<dd>The source X coordinate of the sub-image to copy.</dd> 
<dt><i>src_y</i></dt> 
<dd>The source Y coordinate of the sub-image to copy.</dd> 
<dt><i>src_width</i></dt> 
<dd>The width, in source image coordinates, of the data to copy from the source. The X server will use this to determine the amount of data to copy. The amount of the destination image that is overwritten is determined automatically.</dd> 
<dt><i>src_height</i></dt> 
<dd>The height, in source image coordinates, of the data to copy from the source. The X server will use this to determine the amount of data to copy. The amount of the destination image that is overwritten is determined automatically.</dd> 
<dt><i>dst_x</i></dt> 
<dd>The X coordinate on the destination drawable to copy to.</dd> 
<dt><i>dst_y</i></dt> 
<dd>The Y coordinate on the destination drawable to copy to.</dd> 
<dt><i>depth</i></dt> 
<dd>The depth to use.</dd> 
<dt><i>format</i></dt> 
<dd>The format of the image being drawn. If it is XYBitmap, depth must be 1, or a &quot;BadMatch&quot; error results. The foreground pixel in the GC determines the source for the one bits in the image, and the background pixel determines the source for the zero bits. For XYPixmap and ZPixmap, the depth must match the depth of the drawable, or a &quot;BadMatch&quot; error results.</dd> 
<dt><i>send_event</i></dt> 
<dd>True if the server should send an XCB_SHM_COMPLETION event when the blit completes.</dd> 
<dt><i>shmseg</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset that the source image starts at.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Copy data from the shared memory to the specified drawable. The amount of bytes written to the destination image is always equal to the number of bytes read from the shared memory segment.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_shm_put_image_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from shm.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
