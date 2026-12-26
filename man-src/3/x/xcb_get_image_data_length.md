---
title: "xcb_get_image_data_length(3)"
name: "xcb_get_image_data_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_image_data_length/"
description: "xcb_get_image -"
---

<p>xcb_get_image -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_get_image_cookie_t xcb_get_image(xcb_connection_t *conn, uint8_t format, xcb_drawable_t drawable, int16_t x, int16_t y, uint16_t width, uint16_t height, uint32_t plane_mask);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_image_reply_t {
    uint8_t        response_type;
    uint8_t        depth;
    uint16_t       sequence;
    uint32_t       length;
    xcb_visualid_t visual;
    uint8_t        pad0[20];
} xcb_get_image_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_image_reply_t *xcb_get_image_reply(xcb_connection_t *conn, xcb_get_image_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint8_t *xcb_get_image_data(const xcb_get_image_request_t *reply);
int xcb_get_image_data_length(const xcb_get_image_reply_t *reply);
xcb_generic_iterator_t xcb_get_image_data_end(const xcb_get_image_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>format</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_IMAGE_FORMAT_XY_BITMAP</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_IMAGE_FORMAT_XY_PIXMAP</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_IMAGE_FORMAT_Z_PIXMAP</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>
<dl> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>plane_mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_IMAGE</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>depth</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>visual</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_image_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_image_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_image_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
