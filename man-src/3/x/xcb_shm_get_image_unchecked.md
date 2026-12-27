---
title: "xcb_shm_get_image_unchecked(3)"
name: "xcb_shm_get_image_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shm_get_image_unchecked/"
description: "xcb_shm_get_image – Copies data from the specified drawable to the shared memory segment."
---

<p>xcb_shm_get_image – Copies data from the specified drawable to the shared memory segment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shm.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_shm_get_image_cookie_t xcb_shm_get_image(xcb_connection_t *conn, xcb_drawable_t drawable, int16_t x, int16_t y, uint16_t width, uint16_t height, uint32_t plane_mask, uint8_t format, xcb_shm_seg_t shmseg, uint32_t offset);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_shm_get_image_reply_t {
    uint8_t        response_type;
    uint8_t        depth;
    uint16_t       sequence;
    uint32_t       length;
    xcb_visualid_t visual;
    uint32_t       size;
} xcb_shm_get_image_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_shm_get_image_reply_t *xcb_shm_get_image_reply(xcb_connection_t *conn, xcb_shm_get_image_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>The drawable to copy the image out of.</dd> 
<dt><i>x</i></dt> 
<dd>The X coordinate in the drawable to begin copying at.</dd> 
<dt><i>y</i></dt> 
<dd>The Y coordinate in the drawable to begin copying at.</dd> 
<dt><i>width</i></dt> 
<dd>The width of the image to copy.</dd> 
<dt><i>height</i></dt> 
<dd>The height of the image to copy.</dd> 
<dt><i>plane_mask</i></dt> 
<dd>A mask that determines which planes are used.</dd> 
<dt><i>format</i></dt> 
<dd>The format to use for the copy (???).</dd> 
<dt><i>shmseg</i></dt> 
<dd>The destination shared memory segment.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset in the shared memory segment to copy data to.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_SHM_GET_IMAGE</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>depth</i></dt> 
<dd>The depth of the source drawable.</dd> 
<dt><i>visual</i></dt> 
<dd>The visual ID of the source drawable.</dd> 
<dt><i>size</i></dt> 
<dd>The number of bytes copied.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Copy data from the specified drawable to the shared memory segment. The amount of bytes written to the destination image is always equal to the number of bytes read from the shared memory segment.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_shm_get_image_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_shm_get_image_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_shm_get_image_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from shm.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
